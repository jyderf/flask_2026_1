DROP DATABASE IF EXISTS dispositivos_multimedia;
CREATE DATABASE dispositivos_multimedia;
USE dispositivos_multimedia;

CREATE TABLE categoria (
    idcategoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE,
    descripcion TEXT
);

CREATE TABLE dispositivo (
    iddispositivo INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    marca VARCHAR(100),
    precio DECIMAL(10,2),
    idcategoria INT,
    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (idcategoria) REFERENCES categoria(idcategoria)
    );

INSERT INTO categoria (nombre, descripcion) VALUES
('Televisores', 'Pantallas y Smart TV'),
('Audio', 'Parlantes y equipos de sonido'),
('Computadores', 'Laptops y PCs de escritorio');

INSERT INTO dispositivo (nombre, marca, precio, idcategoria) VALUES
('Smart TV 55"', 'Samsung', 2500000, 1),
('Parlante Bluetooth', 'JBL', 350000, 2),
('Laptop Gamer', 'Asus', 5200000, 3);

SELECT d.nombre, d.marca, d.precio, c.nombre AS categoria
FROM dispositivo d
INNER JOIN categoria c ON d.idcategoria = c.idcategoria;