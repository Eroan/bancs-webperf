create table t (id int primary key, email varchar(100), h char(32) as (md5(email)) stored, key kh (h));
insert into t (id, email) values (1,'a@exemple.fr'),(2,'b@exemple.fr');
alter table t modify h char(32) null;
create trigger ti before insert on t for each row set new.h = left(sha2(new.email,256),32);
create trigger tu before update on t for each row set new.h = left(sha2(new.email,256),32);
update t set email = email;
