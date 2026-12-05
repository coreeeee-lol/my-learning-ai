-- Run this once in the Supabase SQL Editor for your project.
-- Keep Row Level Security enabled. The website's service-role key stays on the server only.

create extension if not exists pgcrypto;

create table if not exists public.learning_items (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  filename text not null,
  kind text not null,
  content text not null default '',
  ai_notes text not null default '',
  created_at timestamptz not null default now()
);

create table if not exists public.learning_skills (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  description text not null,
  steps text not null default '',
  created_at timestamptz not null default now()
);

alter table public.learning_items enable row level security;
alter table public.learning_skills enable row level security;

-- Do not add public/anon policies. The backend uses the service-role key,
-- stored only as a private hosting environment variable. Never expose it in HTML.
