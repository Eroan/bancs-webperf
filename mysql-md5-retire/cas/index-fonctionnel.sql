create table t (id int primary key, email varchar(100), key k ((md5(email))));
insert into t (id, email) values (1,'a@exemple.fr'),(2,'b@exemple.fr');
