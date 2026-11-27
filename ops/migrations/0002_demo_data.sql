-- Demo data: 4 shops (clients), 4 hubs, 5 drivers and 14 jobs over the last two weeks.

INSERT INTO clients (id, name, api_key) VALUES
    (1, 'Gulf Gadgets', 'gg-live-4f7d2a9c81e3'),
    (2, 'Dana Books', 'db-live-9b2e61c07fa4'),
    (3, 'Pearl Pets', 'pp-live-35c8e0d1b6a2'),
    (4, 'Oud House', 'oh-live-c1a74f9e28d5');

INSERT INTO hubs (id, name, lat, lon) VALUES
    (1, 'Sitra Hub', 26.1547, 50.6206),
    (2, 'Manama Central', 26.2235, 50.5876),
    (3, 'Muharraq Depot', 26.2572, 50.6119),
    (4, 'Riffa Depot', 26.13, 50.555);

INSERT INTO drivers (id, name, lat, lon, active) VALUES
    (1, 'Hamad Isa', 26.22, 50.58, 1),
    (2, 'Suresh Nair', 26.15, 50.61, 1),
    (3, 'Joseph Mathew', 26.26, 50.62, 1),
    (4, 'Abbas Ali', 26.125, 50.56, 1),
    (5, 'Rajesh Kumar', 26.2, 50.5, 0);

INSERT INTO jobs (id, tracking_no, client_id, consignee, phone, address, area, lat, lon, kg, hub_id, km, driver_id, status, fax_number, created_at, due_at, delivered_at, failed_at, failed_reason) VALUES
    (1, 'SP100001', 1, 'Sara Ahmed', '33445566', 'Flat 4, Building 12, Road 1702, Block 317', 'Manama', 26.2285, 50.586, 1.5, 2, 0.6, 1, 'delivered', NULL, '2026-11-15 06:00', '2026-11-16 06:00', '2026-11-15 13:10', NULL, NULL),
    (2, 'SP100002', 2, 'Ali Redha', '36110022', 'House 31, Road 4105, Block 541', 'Saar', 26.196, 50.493, 2.0, 4, 9.6, 2, 'delivered', NULL, '2026-11-15 08:30', '2026-11-16 08:30', '2026-11-16 10:05', NULL, NULL),
    (3, 'SP100003', 1, 'Noor Khalil', '39220033', 'House 6, Road 238, Block 205', 'Muharraq', 26.254, 50.617, 0.8, 3, 0.6, 3, 'delivered', NULL, '2026-11-16 20:00', '2026-11-17 20:00', '2026-11-18 05:40', NULL, NULL),
    (4, 'SP100004', 3, 'Hessa Buali', '33550044', 'Villa 14, Road 2911, Block 929', 'Riffa', 26.118, 50.562, 4.2, 4, 1.5, 4, 'delivered', NULL, '2026-11-17 22:00', '2026-11-18 22:00', '2026-11-18 19:15', NULL, NULL),
    (5, 'SP100005', 2, 'Mohamed Janahi', '36660055', 'Flat 22, Building 1180, Road 2832, Block 428', 'Seef', 26.233, 50.539, 1.0, 2, 5.0, 1, 'delivered', NULL, '2026-11-18 07:00', '2026-11-19 07:00', '2026-11-18 12:00', NULL, NULL),
    (6, 'SP100006', 4, 'Zainab Mirza', '39770066', 'Flat 7, Building 330, Road 3801, Block 338', 'Adliya', 26.211, 50.594, 3.0, 2, 1.5, 2, 'failed', NULL, '2026-11-18 09:00', '2026-11-19 09:00', NULL, '2026-11-19 11:00', 'No one home'),
    (7, 'SP100007', 1, 'Khalid Bucheeri', '33880077', 'House 9, Road 1012, Block 810', 'Isa Town', 26.174, 50.548, 2.5, 4, 4.9, 1, 'delivered', NULL, '2026-11-19 05:00', '2026-11-20 05:00', '2026-11-22 07:30', NULL, NULL),
    (8, 'SP100008', 3, 'Amina Fakhro', '36990088', 'House 44, Road 1206, Block 1204', 'Hamad Town', 26.115, 50.507, 6.0, 4, 5.1, 3, 'delivered', NULL, '2026-11-22 06:00', '2026-11-23 06:00', '2026-11-22 14:20', NULL, NULL),
    (9, 'SP100009', 2, 'Reem Kanoo', '39001199', 'Villa 3, Road 5, Block 522', 'Budaiya', 26.212, 50.455, 1.2, 2, 13.3, 4, 'delivered', NULL, '2026-11-22 19:30', '2026-11-23 19:30', '2026-11-23 21:10', NULL, NULL),
    (10, 'SP100010', 1, 'Yusuf Almoayyed', '33112200', 'Flat 12, Building 2410, Road 4030, Block 340', 'Juffair', 26.212, 50.605, 0.5, 2, 2.2, 1, 'out_for_delivery', NULL, '2026-11-23 10:00', '2026-11-24 10:00', NULL, NULL, NULL),
    (11, 'SP100011', 4, 'Latifa Zayani', '36223311', 'House 17, Road 410, Block 404', 'Sanabis', 26.225, 50.545, 2.2, 2, 4.3, 2, 'picked_up', NULL, '2026-11-22 23:00', '2026-11-23 23:00', NULL, NULL, NULL),
    (12, 'SP100012', 3, 'Mary O''Neill', '39334422', 'Flat 2, Building 77, Road 7, Block 701', 'Tubli', 26.195, 50.575, 1.8, 2, 3.4, NULL, 'created', NULL, '2026-11-24 05:00', '2026-11-25 05:00', NULL, NULL, NULL),
    (13, 'SP100013', 2, 'Fatima Al-Aali', '33445533', 'House 120, Road 1615, Block 116', 'Hidd', 26.245, 50.655, 3.4, 3, 4.5, 3, 'out_for_delivery', NULL, '2026-11-23 15:00', '2026-11-24 15:00', NULL, NULL, NULL),
    (14, 'SP100014', 1, 'Ebrahim Nass', '36556644', 'Flat 9, Building 610, Road 3410, Block 334', 'Zinj', 26.218, 50.569, 0.9, 2, 2.0, 4, 'delivered', '17001234', '2026-11-23 03:00', '2026-11-24 03:00', '2026-11-23 23:30', NULL, NULL);

INSERT INTO fax_log (job_id, fax_number, sent_at) VALUES (14, '17001234', '2026-11-23 23:30');

INSERT INTO rates (name, value) VALUES ('fuel_fils_per_km', 20);
