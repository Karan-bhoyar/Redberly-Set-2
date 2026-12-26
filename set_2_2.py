#C02. Device Health Summary API


'''
SELECT
    COUNT(r.id) AS reading_count,
    AVG(r.value) AS average_value,
    MAX(r.value) AS maximum_value
FROM devices AS d
LEFT JOIN readings AS r
    ON r.device_id = d.id
    AND r.recorded_at >= %(start)s
    AND r.recorded_at < %(end)s
WHERE d.id = %(device_id)s
AND d.tenant_id = %(authenticated_tenant_id)s
GROUP BY d.id;



CREATE INDEX idx_readings_device_recorded
ON readings(device_id, recorded_at);
'''