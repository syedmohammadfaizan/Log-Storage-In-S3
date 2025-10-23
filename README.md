# 🚀 Event Logging Pipeline using AWS CloudWatch, Lambda, and S3  

## 🧩 Project Overview  
This project demonstrates how to **automate application log collection and storage** using AWS services.  
It captures logs in **CloudWatch**, processes them through a **Lambda function**, and stores them securely in an **S3 bucket** — creating a **serverless and fully automated logging pipeline**.

---

## ⚙️ Architecture  
1. **CloudWatch Logs** – Captures real-time logs from your application.  
2. **Lambda Function** – Automatically triggers whenever new logs are generated.  
3. **S3 Bucket** – Stores processed logs for long-term retention and future analysis.  
4. **IAM Roles** – Ensures secure communication between AWS services.

---

## 🧱 AWS Services Used  
- **Amazon CloudWatch** – For monitoring and log management.  
- **AWS Lambda** – For processing and automation.  
- **Amazon S3** – For log storage.  
- **AWS IAM** – For access management and permissions.

---

## 🪜 Step-by-Step Implementation  

### Step 1: Create an S3 Bucket  
- Go to the S3 console → Create bucket → Give a unique name (e.g., `event-logs-storage`).  
- Keep default settings or enable versioning for safety.  

### Step 2: Set up CloudWatch Log Group  
- Create a new **Log Group** in CloudWatch.  
- Make sure your application is sending logs to it.

### Step 3: Create a Lambda Function  
- Create a new Lambda function (Python or Node.js).  
- Add a trigger → Select **CloudWatch Logs**.  
- Use IAM role with permissions:  
  - `AWSLambdaBasicExecutionRole`  
  - `AmazonS3FullAccess`  

Linkedin Link: https://www.linkedin.com/posts/md-faizan-bb9998234_aws-cloudcomputing-serverless-activity-7387203641427955712-wOjF?utm_source=share&utm_medium=member_desktop&rcm=ACoAADqFwb0B3mY-3tfXzS8MUobP_65azcolSNo