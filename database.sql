CREATE DATABASE Atividades_diarias;
USE Atividades_diarias;

CREATE TABLE tb_usuario(
    usu_email varchar(40) primary key NOT null UNIQUE,
    usu_senha varchar(30) not null UNIQUE


);

CREATE TABLE tb_notas(
    nt_id int primary key auto_increment,
    nt_nota varchar(255), 
    usu_email varchar(40) not null,

    foreign key (usu_email) references tb_usuario(usu_email)

);
