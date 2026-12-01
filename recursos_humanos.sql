CREATE DATABASE  IF NOT EXISTS `recursos_humanos` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `recursos_humanos`;
-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: recursos_humanos
-- ------------------------------------------------------
-- Server version	8.0.46

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cargos`
--

DROP TABLE IF EXISTS `cargos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cargos` (
  `cargo_ID` int NOT NULL,
  `cargo_nombre` varchar(100) NOT NULL,
  `cargo_sueldo_minimo` decimal(10,2) DEFAULT NULL,
  `cargo_sueldo_maximo` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`cargo_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cargos`
--

LOCK TABLES `cargos` WRITE;
/*!40000 ALTER TABLE `cargos` DISABLE KEYS */;
INSERT INTO `cargos` VALUES (1,'Gerente',5000000.00,9000000.00),(2,'Analista',2500000.00,4500000.00),(3,'Auxiliar',1500000.00,2500000.00),(4,'Contador',3000000.00,5500000.00),(5,'Desarrollador',3500000.00,6500000.00),(6,'Auxiliar de Pruebas',1500000.00,3000000.00);
/*!40000 ALTER TABLE `cargos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `ciudades`
--

DROP TABLE IF EXISTS `ciudades`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `ciudades` (
  `ciud_ID` int NOT NULL,
  `ciud_pais_ID` int DEFAULT NULL,
  `ciud_nombre` varchar(100) NOT NULL,
  PRIMARY KEY (`ciud_ID`),
  KEY `ciud_pais_ID` (`ciud_pais_ID`),
  CONSTRAINT `ciudades_ibfk_1` FOREIGN KEY (`ciud_pais_ID`) REFERENCES `paises` (`pais_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ciudades`
--

LOCK TABLES `ciudades` WRITE;
/*!40000 ALTER TABLE `ciudades` DISABLE KEYS */;
INSERT INTO `ciudades` VALUES (1,1,'Bogota'),(2,2,'Ciudad de Mexico'),(3,3,'Buenos Aires'),(4,4,'Lima'),(5,5,'Santiago'),(6,2,'bogota'),(7,6,'Bogota'),(8,6,'Bogota');
/*!40000 ALTER TABLE `ciudades` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `departamentos`
--

DROP TABLE IF EXISTS `departamentos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `departamentos` (
  `dpto_ID` int NOT NULL,
  `dpto_nombre` varchar(100) NOT NULL,
  `dpto_localiz_ID` int DEFAULT NULL,
  PRIMARY KEY (`dpto_ID`),
  KEY `fk_departamentos_localizaciones` (`dpto_localiz_ID`),
  CONSTRAINT `fk_departamentos_localizaciones` FOREIGN KEY (`dpto_localiz_ID`) REFERENCES `localizaciones` (`localiz_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `departamentos`
--

LOCK TABLES `departamentos` WRITE;
/*!40000 ALTER TABLE `departamentos` DISABLE KEYS */;
INSERT INTO `departamentos` VALUES (1,'Recursos Humanos',1),(2,'Tecnologia',2),(3,'Contabilidad',3),(4,'Ventas',4),(5,'Administracion',5),(6,'Meta',6),(7,'Meta',6);
/*!40000 ALTER TABLE `departamentos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `empleados`
--

DROP TABLE IF EXISTS `empleados`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `empleados` (
  `empl_ID` int NOT NULL,
  `empl_primer_nombre` varchar(50) NOT NULL,
  `empl_segundo_nombre` varchar(50) DEFAULT NULL,
  `empl_email` varchar(100) DEFAULT NULL,
  `empl_fecha_nac` date DEFAULT NULL,
  `empl_sueldo` decimal(10,2) DEFAULT NULL,
  `empl_comision` decimal(10,2) DEFAULT NULL,
  `empl_cargo_ID` int DEFAULT NULL,
  `empl_Gerente_ID` int DEFAULT NULL,
  `empl_dpto_ID` int DEFAULT NULL,
  `empl_localiz_ID` int DEFAULT NULL,
  `empl_eliminado` tinyint(1) NOT NULL DEFAULT '0',
  PRIMARY KEY (`empl_ID`),
  KEY `empl_cargo_ID` (`empl_cargo_ID`),
  KEY `empl_Gerente_ID` (`empl_Gerente_ID`),
  KEY `empl_dpto_ID` (`empl_dpto_ID`),
  KEY `fk_empleados_localizaciones` (`empl_localiz_ID`),
  CONSTRAINT `empleados_ibfk_1` FOREIGN KEY (`empl_cargo_ID`) REFERENCES `cargos` (`cargo_ID`),
  CONSTRAINT `empleados_ibfk_2` FOREIGN KEY (`empl_Gerente_ID`) REFERENCES `empleados` (`empl_ID`),
  CONSTRAINT `empleados_ibfk_3` FOREIGN KEY (`empl_dpto_ID`) REFERENCES `departamentos` (`dpto_ID`),
  CONSTRAINT `fk_empleados_localizaciones` FOREIGN KEY (`empl_localiz_ID`) REFERENCES `localizaciones` (`localiz_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `empleados`
--

LOCK TABLES `empleados` WRITE;
/*!40000 ALTER TABLE `empleados` DISABLE KEYS */;
INSERT INTO `empleados` VALUES (1,'Carlos','Andres','carlos@empresa.com','1985-05-10',8000000.00,500000.00,1,NULL,1,11,0),(2,'Maria','Fernanda','maria@empresa.com','1990-08-15',4000000.00,200000.00,2,1,2,2,1),(3,'Juan','David','juan@empresa.com','1995-03-20',2000000.00,100000.00,3,1,3,3,1),(4,'Laura','Camila','laura@empresa.com','1988-11-25',4500000.00,300000.00,4,1,4,4,0),(5,'Andres','Felipe','andres@empresa.com','1993-07-12',5000000.00,250000.00,5,2,2,2,0),(6,'Sara','Natalia','snurrego@polgran.edu.co','2005-02-02',1500000.00,0.00,2,1,1,1,0);
/*!40000 ALTER TABLE `empleados` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `historico`
--

DROP TABLE IF EXISTS `historico`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `historico` (
  `emphist_ID` int NOT NULL,
  `emphist_fecha_retiro` date DEFAULT NULL,
  `emphist_cargo_ID` int DEFAULT NULL,
  `emphist_dpto_ID` int DEFAULT NULL,
  `emphist_empl_ID` int DEFAULT NULL,
  PRIMARY KEY (`emphist_ID`),
  KEY `emphist_cargo_ID` (`emphist_cargo_ID`),
  KEY `emphist_dpto_ID` (`emphist_dpto_ID`),
  KEY `fk_historico_empleados` (`emphist_empl_ID`),
  CONSTRAINT `fk_historico_empleados` FOREIGN KEY (`emphist_empl_ID`) REFERENCES `empleados` (`empl_ID`),
  CONSTRAINT `historico_ibfk_1` FOREIGN KEY (`emphist_cargo_ID`) REFERENCES `cargos` (`cargo_ID`),
  CONSTRAINT `historico_ibfk_2` FOREIGN KEY (`emphist_dpto_ID`) REFERENCES `departamentos` (`dpto_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `historico`
--

LOCK TABLES `historico` WRITE;
/*!40000 ALTER TABLE `historico` DISABLE KEYS */;
INSERT INTO `historico` VALUES (1,'2023-05-15',1,1,1),(2,'2023-08-20',2,2,2),(3,'2024-01-10',3,3,3),(4,'2024-04-25',4,4,4),(5,'2024-09-30',5,5,5),(6,'2026-12-01',2,2,2),(7,'2026-12-01',3,3,3);
/*!40000 ALTER TABLE `historico` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `localizaciones`
--

DROP TABLE IF EXISTS `localizaciones`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `localizaciones` (
  `localiz_ID` int NOT NULL,
  `localiz_ciudad_ID` int DEFAULT NULL,
  `localiz_direccion` varchar(150) NOT NULL,
  PRIMARY KEY (`localiz_ID`),
  KEY `localiz_ciudad_ID` (`localiz_ciudad_ID`),
  CONSTRAINT `localizaciones_ibfk_1` FOREIGN KEY (`localiz_ciudad_ID`) REFERENCES `ciudades` (`ciud_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `localizaciones`
--

LOCK TABLES `localizaciones` WRITE;
/*!40000 ALTER TABLE `localizaciones` DISABLE KEYS */;
INSERT INTO `localizaciones` VALUES (1,1,'Calle 100 # 15-20'),(2,2,'Avenida Reforma 100'),(3,3,'Avenida Corrientes 500'),(4,4,'Avenida Arequipa 120'),(5,5,'Avenida Libertador 300'),(6,3,'3'),(7,6,'Calle 123 #45-20'),(8,6,'Calle 150 #20-30'),(9,6,'Calle 123 #45-20, '),(10,6,'Calle 123 #45-20'),(11,6,'Calle 150 #20-30');
/*!40000 ALTER TABLE `localizaciones` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `paises`
--

DROP TABLE IF EXISTS `paises`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `paises` (
  `pais_ID` int NOT NULL,
  `pais_nombre` varchar(100) NOT NULL,
  PRIMARY KEY (`pais_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `paises`
--

LOCK TABLES `paises` WRITE;
/*!40000 ALTER TABLE `paises` DISABLE KEYS */;
INSERT INTO `paises` VALUES (1,'Colombia'),(2,'Mexico'),(3,'Argentina'),(4,'Peru'),(5,'Chile'),(6,'Colombia Prueba'),(7,'Colombia Prueba'),(8,'Colombia Prueba.'),(9,'colombia'),(10,'c'),(11,'c'),(12,'argentina'),(13,'arg'),(14,'Colombia'),(15,'Colombia Prueba'),(16,'Colombia');
/*!40000 ALTER TABLE `paises` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping routines for database 'recursos_humanos'
--
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-01 18:35:09
