-- Eagle Fitness booking app: database for Supabase (Postgres). Safe to run again.
-- One transaction: if any line fails, nothing changes and the old version keeps working.
-- Visitors can do two things only: send a requirement, and follow their own with its secret token.
-- Everything else needs a signed-in person who is listed in public.staff.

begin;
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
-- rev counts the changes to a row, so the app can ask "anything new?" cheaply
alter table public.leads add column if not exists rev int not null default 0;
create index if not exists leads_created on public.leads(created_at desc);
create index if not exists leads_status on public.leads(status,id desc);
create index if not exists leads_phone on public.leads(phone,created_at);
create index if not exists leads_trainer on public.leads(trainer_id);

create table if not exists public.lead_log(
  id bigint generated always as identity primary key,
  lead_id bigint not null references public.leads(id) on delete cascade,
  at timestamptz not null default now(),
  status text, note text check(char_length(note)<=300),
  by_user uuid default auth.uid() references auth.users(id) on delete set null);
-- a note sent twice (double tap, retry on a weak network) is stored once
alter table public.lead_log add column if not exists key uuid;
create unique index if not exists lead_log_key on public.lead_log(key);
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

create or replace function private.bump_lead() returns trigger language plpgsql set search_path='' as $$begin new.rev=old.rev+1;return new;end$$;
revoke all on function private.bump_lead() from public;
drop trigger if exists bump_lead on public.leads;
create trigger bump_lead before update on public.leads for each row execute function private.bump_lead();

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
grant insert(lead_id,note,key) on public.lead_log to authenticated;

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
-- who sent how many requirements: only a scrambled form of the network address, kept for one day
create table if not exists private.salt(one boolean primary key default true check(one),v uuid not null default gen_random_uuid());
insert into private.salt default values on conflict do nothing;
create table if not exists private.hits(k text not null,at timestamptz not null default now());
create index if not exists hits_k on private.hits(k,at);
create or replace function private.caller() returns text language plpgsql stable security definer set search_path='' as $$
declare h jsonb;ip text;
begin
  h:=nullif(current_setting('request.headers',true),'')::jsonb;
  ip:=coalesce(h->>'cf-connecting-ip',btrim(split_part(h->>'x-forwarded-for',',',1)));
  if coalesce(ip,'')='' then return null; end if;
  return encode(sha256(convert_to((select v from private.salt)||ip,'UTF8')),'hex');
end$$;
revoke all on function private.caller() from public;

create or replace function public.submit_lead(p jsonb) returns jsonb language plpgsql security definer set search_path='' as $$
declare r public.leads;tok uuid:=(p->>'token')::uuid;ph text:=p->>'phone';who text:=private.caller();
begin
  -- one at a time, so that two at the same moment cannot slip past the limits
  perform pg_advisory_xact_lock(74201);
  select * into r from public.leads where token=tok;
  if found then return jsonb_build_object('id','EF'||r.id,'at',r.created_at); end if;
  if (select count(*) from public.leads where phone=ph and created_at>now()-interval '1 day')>=3 then
    raise exception 'This number has already sent 3 requirements today. Please call us.'; end if;
  if (select count(*) from public.leads where created_at>now()-interval '1 hour')>=200 then
    raise exception 'We are receiving many requests right now. Please try again later.'; end if;
  -- many phones share one address on mobile internet, so this limit is wide
  if who is not null then
    delete from private.hits where at<now()-interval '1 day';
    if (select count(*) from private.hits where k=who and at>now()-interval '1 hour')>=20 then
      raise exception 'Too many requests from this network. Please try again later, or call us.'; end if;
    insert into private.hits(k) values(who);
  end if;
  insert into public.leads(token,name,phone,age,gender,area,address,goals,type,days,time,per,dur,budget,notes)
  values(tok,btrim(p->>'name'),ph,(p->>'age')::int,p->>'gender',p->>'area',coalesce(btrim(p->>'address'),''),
    array(select jsonb_array_elements_text(p->'goals')),p->>'type',array(select jsonb_array_elements_text(p->'days')),
    p->>'time',(p->>'per')::int,p->>'dur',p->>'budget',coalesce(btrim(p->>'notes'),'')) returning * into r;
  return jsonb_build_object('id','EF'||r.id,'at',r.created_at);
end$$;

-- all requests of one phone in one call
drop function if exists public.track_lead(uuid);
create or replace function public.track_leads(ts uuid[]) returns jsonb language sql stable security definer set search_path='' as $$
  select coalesce(jsonb_agg(jsonb_build_object('token',l.token,'status',l.status,'trial',l.trial_at,'trainerName',tr.name,
    'log',(select coalesce(jsonb_agg(jsonb_build_object('s',g.status,'at',g.at) order by g.at,g.id),'[]') from public.lead_log g where g.lead_id=l.id and g.status is not null))),'[]')
  from public.leads l left join public.trainers tr on tr.id=l.trainer_id where l.token=any(ts[1:30])$$;

-- ===== staff (these run with the caller's own rights, so the rules above apply) =====
drop function if exists public.staff_data();
-- the dashboard in one small answer; if nothing changed since the last answer, only its mark comes back
create or replace function public.staff_home(since text default null) returns jsonb language plpgsql stable security invoker set search_path='' as $$
declare d jsonb;v text;
begin
  if not exists(select 1 from public.staff where user_id=(select auth.uid())) then return jsonb_build_object('me',null); end if;
  select jsonb_build_object(
    'me',(select jsonb_build_object('id',user_id,'name',name,'role',role) from public.staff where user_id=(select auth.uid())),
    'team',(select coalesce(jsonb_agg(jsonb_build_object('id',user_id,'name',name,'role',role) order by created_at),'[]') from public.staff),
    'trainers',(select coalesce(jsonb_agg(to_jsonb(t)||jsonb_build_object('n',coalesce(c.n,0)) order by t.id),'[]') from public.trainers t
      left join(select trainer_id,count(*) n from public.leads where status in('trial','confirmed','active') group by trainer_id) c on c.trainer_id=t.id),
    'counts',(select coalesce(jsonb_object_agg(status,n),'{}') from(select status,count(*) n from public.leads group by status) x),
    'trials',(select coalesce(jsonb_agg(to_jsonb(l)-'token'-'rev' order by l.trial_at),'[]') from(select * from public.leads where status='trial' and trial_at>now()-interval '1 day' order by trial_at limit 3) l),
    'recent',(select coalesce(jsonb_agg(to_jsonb(l)-'token'-'rev' order by l.id desc),'[]') from(select * from public.leads order by id desc limit 4) l),
    'mark',(select jsonb_build_array(count(*),coalesce(sum(rev),0),(select count(*) from public.lead_log)) from public.leads)) into d;
  v:=md5(d::text);
  return case when v=since then jsonb_build_object('v',v) else d||jsonb_build_object('v',v) end;
end$$;

-- the enquiry list, a page at a time. "before" is the last number already on screen
create or replace function public.leads_page(st text default null,q text default null,before bigint default null,lim int default 30) returns jsonb language sql stable security invoker set search_path='' as $$
  with f as(select l.* from public.leads l where (st is null or l.status=st) and (coalesce(btrim(q),'')='' or
      concat_ws(' ',l.name,l.area,'EF'||l.id,l.phone,array_to_string(l.goals,' ')) ilike '%'||replace(replace(replace(btrim(q),'\','\\'),'%','\%'),'_','\_')||'%')),
    p as(select * from f where before is null or id<before order by id desc limit least(greatest(lim,1),120)+1)
  select jsonb_build_object(
    'total',case when before is null then(select count(*) from f) end,
    'more',(select count(*) from p)>least(greatest(lim,1),120),
    'rows',(select coalesce(jsonb_agg(to_jsonb(x)-'token'-'rev' order by x.id desc),'[]') from(select * from p order by id desc limit least(greatest(lim,1),120)) x))$$;

-- one enquiry with its history
create or replace function public.lead_one(lead bigint) returns jsonb language sql stable security invoker set search_path='' as $$
  select (to_jsonb(l)-'token'-'rev')||jsonb_build_object('log',
    (select coalesce(jsonb_agg(jsonb_build_object('s',g.status,'t',g.note,'at',g.at,'by',s.name) order by g.at,g.id),'[]') from public.lead_log g left join public.staff s on s.user_id=g.by_user where g.lead_id=l.id))
  from public.leads l where l.id=lead$$;

create or replace function public.update_lead(lead bigint,p jsonb) returns void language plpgsql security invoker set search_path='' as $$
begin
  update public.leads set
    status=coalesce(p->>'status',status),
    trial_at=case when p?'trial' then (p->>'trial')::timestamptz else trial_at end,
    trainer_id=case when p?'trainer' then (p->>'trainer')::bigint else trainer_id end where id=lead;
  if not found then raise exception 'Enquiry not found, or you do not have permission.'; end if;
end$$;
drop function if exists public.add_note(bigint,text);
create or replace function public.add_note(lead bigint,note text,key uuid default null) returns void language sql security invoker set search_path='' as $$insert into public.lead_log(lead_id,note,key) values(lead,btrim(add_note.note),add_note.key) on conflict do nothing$$;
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

-- ===== health: how fast the app answers and what fails. Never who, only which call =====
create table if not exists private.calls(at timestamptz not null default now(),fn text not null,ms int not null,status int not null,staff boolean not null);
create index if not exists calls_at on private.calls(at);
create or replace function public.log_calls(p jsonb) returns void language plpgsql security definer set search_path='' as $$
begin
  if jsonb_typeof(p->'calls') is distinct from 'array' or jsonb_array_length(p->'calls')>40 then return; end if;
  delete from private.calls where at<now()-interval '14 days';
  if (select count(*) from private.calls where at>now()-interval '1 hour')>=5000 then return; end if;
  insert into private.calls(fn,ms,status,staff)
  select x->>'fn',least((x->>'ms')::numeric,120000)::int,(x->>'status')::int,private.is_staff() from jsonb_array_elements(p->'calls') x
  where x->>'fn' ~ '^[a-z_]{1,30}$' and x->>'ms' ~ '^[0-9]{1,7}$' and x->>'status' ~ '^[0-9]{1,3}$';
end$$;

-- ===== backups: one copy a day inside the database, kept for 14 days =====
create table if not exists private.backups(day date primary key,made_at timestamptz not null default now(),data jsonb not null);
create or replace function private.everything() returns jsonb language sql stable security definer set search_path='' as $$
  select jsonb_build_object('app','eagle-fitness','made_at',now(),
    'staff',(select coalesce(jsonb_agg(to_jsonb(t)),'[]') from public.staff t),'trainers',(select coalesce(jsonb_agg(to_jsonb(t) order by id),'[]') from public.trainers t),
    'leads',(select coalesce(jsonb_agg(to_jsonb(t) order by id),'[]') from public.leads t),'lead_log',(select coalesce(jsonb_agg(to_jsonb(t) order by id),'[]') from public.lead_log t))$$;
create or replace function private.take_backup() returns void language sql security definer set search_path='' as $$
  insert into private.backups(day,data) values(current_date,private.everything()) on conflict(day) do update set data=excluded.data,made_at=now();
  delete from private.backups where day<current_date-14$$;
-- Puts back what is missing. Rows that still exist are left as they are. Run from the SQL Editor only.
create or replace function private.restore(b jsonb) returns text language plpgsql security definer set search_path='' as $$
declare a int;c int;
begin
  if b->>'app' is distinct from 'eagle-fitness' then raise exception 'This is not an Eagle Fitness backup.'; end if;
  alter table public.leads disable trigger log_lead;
  insert into public.staff select t.* from jsonb_populate_recordset(null::public.staff,b->'staff') t where exists(select 1 from auth.users u where u.id=t.user_id) on conflict do nothing;
  insert into public.trainers overriding system value select * from jsonb_populate_recordset(null::public.trainers,b->'trainers') on conflict do nothing;
  insert into public.leads overriding system value select * from jsonb_populate_recordset(null::public.leads,b->'leads') on conflict do nothing;
  get diagnostics a=row_count;
  insert into public.lead_log(id,lead_id,at,status,note,by_user,key) overriding system value
    select t.id,t.lead_id,t.at,t.status,t.note,(select u.id from auth.users u where u.id=t.by_user),t.key from jsonb_populate_recordset(null::public.lead_log,b->'lead_log') t
    where exists(select 1 from public.leads l where l.id=t.lead_id) on conflict do nothing;
  get diagnostics c=row_count;
  alter table public.leads enable trigger log_lead;
  -- never hand out a number that is in use
  perform setval(pg_get_serial_sequence('public.leads','id'),greatest((select max(id) from public.leads),(select last_value from public.leads_id_seq)));
  perform setval(pg_get_serial_sequence('public.lead_log','id'),greatest((select max(id) from public.lead_log),(select last_value from public.lead_log_id_seq)));
  perform setval(pg_get_serial_sequence('public.trainers','id'),greatest((select max(id) from public.trainers),(select last_value from public.trainers_id_seq)));
  return a||' enquiries and '||c||' history lines restored';
end$$;
create or replace function private.restore_day(d date) returns text language plpgsql security definer set search_path='' as $$
declare b jsonb;begin select data into b from private.backups where day=d;if b is null then raise exception 'There is no backup of that day.';end if;return private.restore(b);end$$;
revoke all on function private.everything(),private.take_backup(),private.restore(jsonb),private.restore_day(date) from public;

create or replace function public.export_all() returns jsonb language plpgsql security definer set search_path='' as $$
begin if not private.is_owner() then raise exception 'Only the owner can download the data.'; end if;return private.everything();end$$;
create or replace function public.health() returns jsonb language plpgsql stable security definer set search_path='' as $$
begin
  if not private.is_owner() then raise exception 'Only the owner can see this page.'; end if;
  return jsonb_build_object('backup',(select max(made_at) from private.backups),'copies',(select count(*) from private.backups),
    'calls',(select coalesce(jsonb_agg(jsonb_build_object('fn',fn,'n',n,'p50',p50,'p95',p95,'bad',bad) order by n desc),'[]') from(
      select fn,count(*) n,round(percentile_cont(.5) within group(order by ms)) p50,round(percentile_cont(.95) within group(order by ms)) p95,count(*) filter(where status=0 or status>=500) bad
      from private.calls where at>now()-interval '7 days' group by fn) x));
end$$;

-- 2:00 at night in India, every night. Without pg_cron everything else still works
do $$begin
  execute 'create extension if not exists pg_cron';
  execute $c$select cron.schedule('eagle-backup','30 20 * * *','select private.take_backup()')$c$;
exception when others then raise notice 'Nightly backup is not on: %. Turn on pg_cron in Database > Extensions, then run this file again.',sqlerrm;end$$;

-- close everything, then open exactly what each kind of person needs
do $$declare f record;begin
  for f in select p.oid::regprocedure sig from pg_proc p join pg_namespace n on n.oid=p.pronamespace where n.nspname='public' and p.proname in
    ('submit_lead','track_leads','log_calls','staff_home','leads_page','lead_one','update_lead','add_note','delete_lead','add_trainer','remove_trainer','add_staff','remove_staff','export_all','health')
  loop execute 'revoke all on function '||f.sig||' from public,anon,authenticated';end loop;end$$;
grant execute on function public.submit_lead(jsonb),public.track_leads(uuid[]),public.log_calls(jsonb) to anon,authenticated;
grant execute on function public.staff_home(text),public.leads_page(text,text,bigint,int),public.lead_one(bigint),public.update_lead(bigint,jsonb),public.add_note(bigint,text,uuid),public.delete_lead(bigint),public.add_trainer(text,text,text),public.remove_trainer(bigint),public.add_staff(text,text,text),public.remove_staff(uuid),public.export_all(),public.health() to authenticated;
commit;

-- First owner: make the login in Supabase > Authentication > Add user, then run this once with that email:
-- insert into public.staff(user_id,name,role) select id,'Owner','owner' from auth.users where email='YOUR EMAIL';
