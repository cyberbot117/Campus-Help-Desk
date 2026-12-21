-- 1. Which devices need repair?
SELECT *
FROM devices
WHERE status = 'Repair'
ORDER BY device_id;

-- 2. Who has an active laptop?
SELECT device_id, assigned_to
FROM devices
WHERE device_type = 'Laptop' AND status = 'Active'
ORDER BY device_id;

-- 3. How many devices have each status?
SELECT status, COUNT(*) AS device_count
FROM devices
GROUP BY status
ORDER BY device_count DESC, status;
