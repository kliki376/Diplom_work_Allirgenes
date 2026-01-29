-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Create custom types
CREATE TYPE user_role AS ENUM ('customer', 'vendor', 'admin');
CREATE TYPE order_status AS ENUM ('pending', 'confirmed', 'preparing', 'delivering', 'completed', 'cancelled');
CREATE TYPE dish_status AS ENUM ('active', 'processing', 'pending', 'inactive');

-- Create tables will be handled by Alembic migrations
-- This file is for initial database setup only
