-- stand-in for what Supabase provides, in a new empty test database
do $$begin create role anon nologin;exception when duplicate_object then null;end$$;
do $$begin create role authenticated nologin;exception when duplicate_object then null;end$$;
create schema auth;
grant usage on schema auth to anon,authenticated;
grant usage on schema public to anon,authenticated;
-- Supabase grants everything on public by default; copied so the revokes in schema.sql are really tested
alter default privileges in schema public grant all on tables to anon,authenticated;
alter default privileges in schema public grant all on functions to anon,authenticated;
alter default privileges in schema public grant all on sequences to anon,authenticated;
create table auth.users(id uuid primary key default gen_random_uuid(),email text,pw text,email_confirmed_at timestamptz default now());
create function auth.uid() returns uuid language sql stable as $$select nullif(current_setting('request.sub',true),'')::uuid$$;
insert into auth.users(email,pw) values('owner@x.test','ownerpass1'),('staff@x.test','staffpass1'),('stranger@x.test','strangerpass');
