create table t (id int primary key, email varchar(100), jeton char(32));
insert into t (id, email) values (1,'a@exemple.fr'),(2,'b@exemple.fr');
create table u (id int primary key, user_pass varchar(255));
insert into u values (1,'x');
create view v as select id, md5(email) as h from t;
create trigger tr before insert on t for each row set new.jeton = md5(new.email);
create procedure p() select sha1(email) from t where id = 1;
