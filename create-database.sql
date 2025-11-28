CREATE DATABASE pokemoncollector;

CREATE USER pokemon_admin WITH PASSWORD 'password';

GRANT ALL PRIVILEGES ON DATABASE catcollector TO pokemon_admin;
