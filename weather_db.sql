-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 13, 2026 at 11:58 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `weather_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `weather_logs`
--

CREATE TABLE `weather_logs` (
  `id` int(11) NOT NULL,
  `city` varchar(50) NOT NULL,
  `temperature` float NOT NULL,
  `humidity` float NOT NULL,
  `wind_speed` float NOT NULL,
  `recorded_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `weather_logs`
--

INSERT INTO `weather_logs` (`id`, `city`, `temperature`, `humidity`, `wind_speed`, `recorded_at`) VALUES
(1, 'Indore', 22.2, 58, 0.2, '2026-12-09 17:47:54'),
(2, 'Indore', 22.2, 58, 0.2, '2026-12-09 17:49:35'),
(3, 'Dhārāvi', 26.9, 57, 6.1, '2026-12-09 17:53:29'),
(4, 'Fatēhgad', 0.6, 93, 2.3, '2026-12-11 13:38:06'),
(5, 'Fatēhgad', 0.6, 93, 2.3, '2026-12-11 13:38:09'),
(6, 'Jabalpur', 22.2, 72, 10.8, '2026-12-11 17:34:38'),
(7, 'Raipur', 21.4, 80, 7.4, '2026-12-11 17:35:21'),
(8, 'Manāwar', 21, 64, 8.9, '2026-12-11 17:35:53'),
(9, 'Gwalior', 19.9, 88, 0.5, '2026-12-11 17:36:13');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `weather_logs`
--
ALTER TABLE `weather_logs`
  ADD PRIMARY KEY (`id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `weather_logs`
--
ALTER TABLE `weather_logs`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
