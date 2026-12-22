-- Eagle Fitness booking app: database for Supabase (Postgres). Safe to run again.
-- Visitors can do two things only: send a requirement, and follow their own with its secret token.
-- Everything else needs a signed-in person who is listed in public.staff.

create schema if not exists private;
revoke all on schema private from public;
grant usage on schema private to authenticated;

create table if not exists public.staff(
  user_id uuid primary key references auth.users(id) on delete cascade,
  name text not null check(char_length(name) between 1 and 60),
  role text not null default 'staff' check(role in('owner','staff')),
  created_at timestamptz not null default now());

create table if not exists public.trainers(
  id bigint generated always as identity primary key,
  name text not null check(char_length(name) between 1 and 60),
  area text not null default '' check(char_length(area)<=120),
  skill text not null default '' check(char_length(skill)<=120));

create table if not exists public.leads(
  id bigint generated always as identity(start with 1001) primary key,
  token uuid not null unique,
  created_at timestamptz not null default now(),
  name text not null check(char_length(name) between 2 and 60),
  phone text not null check(phone ~ '^[6-9][0-9]{9}$'),
  age int not null check(age between 4 and 100),
  gender text not null check(char_length(gender)<=20),
  area text not null check(char_length(area) between 1 and 60),
  address text not null default '' check(char_length(address)<=300),
  goals text[] not null check(cardinality(goals) between 1 and 12 and char_length(array_to_string(goals,','))<=400),
  type text not null check(char_length(type) between 1 and 40),
  days text[] not null check(cardinality(days) between 1 and 7 and char_length(array_to_string(days,','))<=60),
  time text not null check(char_length(time) between 1 and 40),
  per int not null check(per between 1 and 7),
  dur text not null check(char_length(dur)<=20),
  budget text not null check(char_length(budget)<=60),
  notes text not null default '' check(char_length(notes)<=500),
  status text not null default 'new' check(status in('new','contacted','trial','confirmed','active','completed','lost')),
  trial_at timestamptz,
  trainer_id bigint references public.trainers(id) on delete set null);
create index if not exists leads_created on public.leads(created_at desc);
create index if not exists leads_phone on public.leads(phone,created_at);
create index if not exists leads_trainer on public.leads(trainer_id);

create table if not exists public.lead_log(
  id bigint generated always as identity primary key,
  lead_id bigint not null references public.leads(id) on delete cascade,
  at timestamptz not null default now(),
  status text, note text check(char_length(note)<=300),
  by_user uuid default auth.uid() references auth.users(id) on delete set null);
create index if not exists lead_log_lead on public.lead_log(lead_id,at);
create index if not exists lead_log_user on public.lead_log(by_user);

-- who is asking
create or replace function private.is_staff() returns boolean language sql stable security definer set search_path='' as
$$select exists(select 1 from public.staff where user_id=(select auth.uid()))$$;
create or replace function private.is_owner() returns boolean language sql stable security definer set search_path='' as
$$select exists(select 1 from public.staff where user_id=(select auth.uid()) and role='owner')$$;
revoke all on function private.is_staff(),private.is_owner() from public;
grant execute on function private.is_staff(),private.is_owner() to authenticated;

-- history writes itself
create or replace function private.log_lead() returns trigger language plpgsql security definer set search_path='' as $$
begin
  if tg_op='INSERT' then insert into public.lead_log(lead_id,status) values(new.id,new.status);
  else
    if new.status is distinct from old.status then insert into public.lead_log(lead_id,status) values(new.id,new.status); end if;
    if new.trainer_id is distinct from old.trainer_id and new.trainer_id is not null then
      insert into public.lead_log(lead_id,note) select new.id,'Trainer assigned: '||t.name from public.trainers t where t.id=new.trainer_id; end if;
  end if;
  return new;
end$$;
revoke all on function private.log_lead() from public;
drop trigger if exists log_lead on public.leads;
create trigger log_lead after insert or update on public.leads for each row execute function private.log_lead();

-- table access: nothing for visitors, the minimum for staff
alter table public.staff enable row level security;
alter table public.trainers enable row level security;
alter table public.leads enable row level security;
alter table public.lead_log enable row level security;
revoke all on public.staff,public.trainers,public.leads,public.lead_log from anon,authenticated;
grant select on public.staff to authenticated;
grant select,insert,delete on public.trainers to authenticated;
grant select,delete on public.leads to authenticated;
grant update(status,trial_at,trainer_id) on public.leads to authenticated;
grant select on public.lead_log to authenticated;
grant insert(lead_id,note) on public.lead_log to authenticated;

do $$declare p record;begin for p in select policyname,tablename from pg_policies where schemaname='public' and tablename in('staff','trainers','leads','lead_log') loop execute format('drop policy %I on public.%I',p.policyname,p.tablename);end loop;end$$;
create policy staff_read on public.staff for select to authenticated using((select private.is_staff()));
create policy trainers_read on public.trainers for select to authenticated using((select private.is_staff()));
create policy trainers_add on public.trainers for insert to authenticated with check((select private.is_staff()));
create policy trainers_delete on public.trainers for delete to authenticated using((select private.is_owner()));
create policy leads_read on public.leads for select to authenticated using((select private.is_staff()));
create policy leads_update on public.leads for update to authenticated using((select private.is_staff())) with check((select private.is_staff()));
create policy leads_delete on public.leads for delete to authenticated using((select private.is_owner()));
create policy log_read on public.lead_log for select to authenticated using((select private.is_staff()));
create policy log_add on public.lead_log for insert to authenticated with check((select private.is_staff()));

-- ===== visitors =====
create or replace function public.submit_lead(p jsonb) returns jsonb language plpgsql security definer set search_path='' as $$
declare r public.leads;tok uuid:=(p->>'token')::uuid;ph text:=p->>'phone';
begin
  select * into r from public.leads where token=tok;
  if found then return jsonb_build_object('id','EF'||r.id,'at',r.created_at); end if;
  if (select count(*) from public.leads where phone=ph and created_at>now()-interval '1 day')>=3 then
    raise exception 'This number has already sent 3 requirements today. Please call us.'; end if;
  if (select count(*) from public.leads where created_at>now()-interval '1 hour')>=200 then
    raise exception 'We are receiving many requests right now. Please try again later.'; end if;
  insert into public.leads(token,name,phone,age,gender,area,address,goals,type,days,time,per,dur,budget,notes)
  values(tok,btrim(p->>'name'),ph,(p->>'age')::int,p->>'gender',p->>'area',coalesce(btrim(p->>'address'),''),
    array(select jsonb_array_elements_text(p->'goals')),p->>'type',array(select jsonb_array_elements_text(p->'days')),
    p->>'time',(p->>'per')::int,p->>'dur',p->>'budget',coalesce(btrim(p->>'notes'),'')) returning * into r;
  return jsonb_build_object('id','EF'||r.id,'at',r.created_at);
end$$;

create or replace function public.track_lead(t uuid) returns jsonb language sql stable security definer set search_path='' as $$
  select jsonb_build_object('status',l.status,'trial',l.trial_at,'trainerName',tr.name,
    'log',(select coalesce(jsonb_agg(jsonb_build_object('s',g.status,'at',g.at) order by g.at,g.id),'[]') from public.lead_log g where g.lead_id=l.id and g.status is not null))
  from public.leads l left join public.trainers tr on tr.id=l.trainer_id where l.token=t$$;

-- ===== staff (these run with the caller's own rights, so the rules above apply) =====
create or replace function public.staff_data() returns jsonb language sql stable security invoker set search_path='' as $$
  select jsonb_build_object(
    'me',(select jsonb_build_object('id',user_id,'name',name,'role',role) from public.staff where user_id=(select auth.uid())),
    'team',(select coalesce(jsonb_agg(jsonb_build_object('id',user_id,'name',name,'role',role) order by created_at),'[]') from public.staff),
    'trainers',(select coalesce(jsonb_agg(to_jsonb(t) order by t.id),'[]') from public.trainers t),
    'leads',(select coalesce(jsonb_agg((to_jsonb(l)-'token')||jsonb_build_object('log',
        (select coalesce(jsonb_agg(jsonb_build_object('s',g.status,'t',g.note,'at',g.at,'by',s.name) order by g.at,g.id),'[]') from public.lead_log g left join public.staff s on s.user_id=g.by_user where g.lead_id=l.id)) order by l.created_at desc,l.id desc),'[]')
      from(select * from public.leads order by created_at desc,id desc limit 1000) l))$$;

create or replace function public.update_lead(lead bigint,p jsonb) returns void language plpgsql security invoker set search_path='' as $$
begin
  update public.leads set
    status=coalesce(p->>'status',status),
    trial_at=case when p?'trial' then (p->>'trial')::timestamptz else trial_at end,
    trainer_id=case when p?'trainer' then (p->>'trainer')::bigint else trainer_id end where id=lead;
  if not found then raise exception 'Enquiry not found, or you do not have permission.'; end if;
end$$;
create or replace function public.add_note(lead bigint,note text) returns void language sql security invoker set search_path='' as $$insert into public.lead_log(lead_id,note) values(lead,btrim(add_note.note))$$;
create or replace function public.delete_lead(lead bigint) returns void language plpgsql security invoker set search_path='' as $$
begin delete from public.leads where id=lead;if not found then raise exception 'Only the owner can delete an enquiry.';end if;end$$;
create or replace function public.add_trainer(name text,area text,skill text) returns void language sql security invoker set search_path='' as $$insert into public.trainers(name,area,skill) values(btrim(add_trainer.name),btrim(add_trainer.area),btrim(add_trainer.skill))$$;
create or replace function public.remove_trainer(trainer bigint) returns void language plpgsql security invoker set search_path='' as $$
begin delete from public.trainers where id=trainer;if not found then raise exception 'Only the owner can remove a trainer.';end if;end$$;

-- team: the owner adds a person whose login already exists (Supabase > Authentication > Add user)
create or replace function public.add_staff(email text,name text,role text) returns void language plpgsql security definer set search_path='' as $$
declare u uuid;
begin
  if not private.is_owner() then raise exception 'Only the owner can change the team.'; end if;
  select id into u from auth.users a where lower(a.email)=lower(btrim(add_staff.email)) and a.email_confirmed_at is not null;
  if u is null then raise exception 'There is no login for this email yet. Add the user in Supabase first.'; end if;
  if u=auth.uid() then raise exception 'You cannot change your own role here.'; end if;
  insert into public.staff(user_id,name,role) values(u,btrim(add_staff.name),add_staff.role)
  on conflict(user_id) do update set name=excluded.name,role=excluded.role;
end$$;
create or replace function public.remove_staff(person uuid) returns void language plpgsql security definer set search_path='' as $$
begin
  if not private.is_owner() then raise exception 'Only the owner can change the team.'; end if;
  if person=auth.uid() then raise exception 'You cannot remove yourself.'; end if;
  delete from public.staff where user_id=person;
end$$;

revoke all on function public.submit_lead(jsonb),public.track_lead(uuid),public.staff_data(),public.update_lead(bigint,jsonb),public.add_note(bigint,text),public.delete_lead(bigint),public.add_trainer(text,text,text),public.remove_trainer(bigint),public.add_staff(text,text,text),public.remove_staff(uuid) from public,anon,authenticated;
grant execute on function public.submit_lead(jsonb),public.track_lead(uuid) to anon,authenticated;
grant execute on function public.staff_data(),public.update_lead(bigint,jsonb),public.add_note(bigint,text),public.delete_lead(bigint),public.add_trainer(text,text,text),public.remove_trainer(bigint),public.add_staff(text,text,text),public.remove_staff(uuid) to authenticated;

-- First owner: make the login in Supabase > Authentication > Add user, then run this once with that email:
-- insert into public.staff(user_id,name,role) select id,'Owner','owner' from auth.users where email='YOUR EMAIL';
