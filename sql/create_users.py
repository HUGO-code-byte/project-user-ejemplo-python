CREATE TABLE IF NOT EXISTS `cantante` (
	`id` INTEGER NOT NULL AUTO_INCREMENT UNIQUE,
	`nombre` VARCHAR(50),
	`instrumento` VARCHAR(20),
	`telefono` VARCHAR(15),
	`email` VARCHAR(50),
	PRIMARY KEY(`id`)
);


CREATE TABLE IF NOT EXISTS `canciones` (
	`id` INTEGER NOT NULL AUTO_INCREMENT UNIQUE,
	`nombre` VARCHAR(50),
	`genero` VARCHAR(50),
	`tipo` VARCHAR(50),
	`id_cantante` INTEGER NOT NULL,
	PRIMARY KEY(`id`)
);


CREATE TABLE IF NOT EXISTS `bibliorato` (
	`id` INTEGER NOT NULL AUTO_INCREMENT UNIQUE,
	`id_cantante` INTEGER NOT NULL,
	`id_cancion` INTEGER,
	`num biblior` INTEGER,
	`año` VARCHAR(255),
	`director` VARCHAR(255),
	PRIMARY KEY(`id`)
);


ALTER TABLE `canciones`
ADD FOREIGN KEY(`id_cantante`) REFERENCES `cantante`(`id`)
ON UPDATE NO ACTION ON DELETE NO ACTION;
ALTER TABLE `bibliorato`
ADD FOREIGN KEY(`id_cantante`) REFERENCES `cantante`(`id`)
ON UPDATE NO ACTION ON DELETE NO ACTION;