create table t (id int primary key, email varchar(100), h char(32) as (md5(email)) stored);
insert into t (id, email) values (1,'a@exemple.fr'),(2,'b@exemple.fr');
