CREATE DATABASE bibliotech;

USE bibliotech;

CREATE TABLE tbl_livros (
    id_livro INT AUTO_INCREMENT PRIMARY KEY,
    titulo_livro VARCHAR(200),
    autor_livro VARCHAR(200),
    ano_livro DATE,
    disponivel_livro BOOLEAN DEFAULT TRUE
);

CREATE TABLE tbl_usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nome_usuario VARCHAR(200),
    telefone_usuario VARCHAR(30),
    email_usuario VARCHAR(200)
);

CREATE TABLE tbl_emprestimos (
    id_emprestimo INT AUTO_INCREMENT PRIMARY KEY,
    id_livro INT,
    id_usuario INT,
    data_emprestimo DATE,
    data_devolucao_emprestimo DATE,
    emprestimo_ativo BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (id_livro) REFERENCES tbl_livros(id_livro),
    FOREIGN KEY (id_usuario) REFERENCES tbl_usuarios(id_usuario)
);

CREATE TABLE tbl_login (
    id_login INT AUTO_INCREMENT PRIMARY KEY,
    usuario_login VARCHAR(100) NOT NULL UNIQUE,
    senha_login VARCHAR(100) NOT NULL
);

insert into tbl_usuarios (nome_usuario, telefone_usuario, email_usuario)
values
('Vitor', '11 96629-5556', 'silvasouzavitorhugo7@gmail.com'),
('Paulo', '11 98926-9076', 'pauloreis@gmail.com');


INSERT INTO tbl_usuarios
(nome_usuario, telefone_usuario, email_usuario)
VALUES

('Lucas Andrade', '11999990001', 'lucas.andrade@gmail.com'),

('Mariana Costa', '11999990002', 'mariana.costa@gmail.com'),

('Felipe Souza', '11999990003', 'felipe.souza@gmail.com'),

('Ana Beatriz', '11999990004', 'ana.beatriz@gmail.com'),

('Carlos Henrique', '11999990005', 'carlos.henrique@gmail.com'),

('Juliana Lima', '11999990006', 'juliana.lima@gmail.com'),

('Pedro Martins', '11999990007', 'pedro.martins@gmail.com'),

('Fernanda Alves', '11999990008', 'fernanda.alves@gmail.com'),

('Rafael Gomes', '11999990009', 'rafael.gomes@gmail.com'),

('Camila Rocha', '11999990010', 'camila.rocha@gmail.com');


INSERT INTO tbl_livros
(titulo_livro, autor_livro, ano_livro, disponivel_livro)
VALUES

('Harry Potter e a Pedra Filosofal', 'J.K. Rowling', '1997-06-26', TRUE),

('O Hobbit', 'J.R.R. Tolkien', '1937-09-21', TRUE),

('Dom Casmurro', 'Machado de Assis', '1899-01-01', TRUE),

('A Revolução dos Bichos', 'George Orwell', '1945-08-17', TRUE),

('Percy Jackson e o Ladrão de Raios', 'Rick Riordan', '2005-06-28', TRUE),

('Jogos Vorazes', 'Suzanne Collins', '2008-09-14', TRUE),

('Código Limpo', 'Robert C. Martin', '2008-08-01', TRUE),

('Python para Iniciantes', 'João Silva', '2020-03-10', TRUE),

('O Pequeno Príncipe', 'Antoine de Saint-Exupéry', '1943-04-06', TRUE),

('Sherlock Holmes', 'Arthur Conan Doyle', '1887-11-01', TRUE);


UPDATE tbl_livros
SET disponivel_livro = FALSE
WHERE id_livro IN (1, 2, 3, 4, 5);

INSERT INTO tbl_emprestimos
(id_livro, id_usuario, data_emprestimo, data_devolucao_emprestimo, emprestimo_ativo)
VALUES

(1, 1, '2025-09-01', '2025-09-10', TRUE),

(2, 2, '2025-09-02', '2025-09-12', TRUE),

(3, 3, '2025-09-03', '2025-09-15', TRUE),

(4, 4, '2025-09-04', '2025-09-14', TRUE),

(5, 5, '2025-09-05', '2025-09-20', TRUE);

INSERT INTO tbl_login
(usuario_login, senha_login)
VALUES
('admin', 'admin');