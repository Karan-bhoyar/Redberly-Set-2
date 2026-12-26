#Evaluate an anomaly-detection model
# A device emits one observation per minute; verified abnormal incidents are rare,and 
#operators dislike unncessary alerts. Propose a basline and candidate model or method,
#how you split data to avoid leakage, how to choose an alert threshold, two merics with 
#their trade-offs, and monitoring after deployment. Assume labels are available for a limited historical interval.


'''


I would develop an API to calculate the health summary of a particular device within a specified time range.

Validate the start and end timestamps and ensure they are valid UTC timestamps.

Check that start < end.

Validate the device ID and apply a reasonable limit to the requested time range.

Authenticate the user and obtain the tenant ID from authentication credentials.

Use SQL LEFT JOIN to retrieve device readings.

Calculate:

COUNT() Total number of readings.

AVG() Average reading value.

MAX() Maximum reading value.

Return HTTP 200 with the count, average and maximum values.

If the device exists but has no readings, return count as 0 and average and maximum as NULL.

Return HTTP 404 if the device does not exist or belongs to another tenant.

Return HTTP 401 if credentials are missing or invalid.

Database optimization:

Create a composite index on readings(device_id, recorded_at) to improve query performance.

C03. Evaluate Anomaly Detection
Answer:

I would evaluate an anomaly detection system by identifying unusual patterns in device readings and comparing different machine learning approaches.

Collect historical device readings and clean the dataset.

Start with a simple baseline model such as Rolling Median or Seasonal Threshold.

Compare the baseline with advanced algorithms such as Isolation Forest.

Use a supervised classification model if enough labelled incident data is available.

Split the dataset chronologically:

Training: Older data.

Validation: Later data.

Testing: Newest untouched data.

Keep observations from the same incident or time window together to avoid data leakage.

Evaluate model performance using:

Precision: Measures how many predicted anomalies are actually anomalies.

Recall: Measures how many actual anomalies the model successfully detects.

Select the alert threshold using validation data to achieve the required alert volume or minimum precision/recall.

After deployment, monitor alert frequency, precision, recall, data drift and device-specific failures.

Improve the model based on operator feedback and newly verified incidents.

Expected result: An accurate anomaly detection system that identifies unusual device behaviour while reducing unnecessary alerts.

'''