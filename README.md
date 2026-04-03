\# 🚀 IoT Data Processing Pipeline (AWS)



\## 📌 Overview



This project implements a \*\*serverless IoT data pipeline\*\* that processes real-time sensor data using AWS services.



\---



\## 🏗 Architecture



MQTT → AWS IoT Core → IoT Rule → Lambda → DynamoDB + S3



\---



\## ⚙️ Technologies Used



\* AWS IoT Core

\* AWS Lambda

\* DynamoDB

\* Amazon S3

\* Python



\---



\## 🔄 Data Flow



1\. Device publishes MQTT message

2\. IoT Rule captures message

3\. Lambda processes and enriches data

4\. Data stored in:



&#x20;  \* DynamoDB (structured)

&#x20;  \* S3 (archival)



\---



\## 📊 Features



\* Real-time processing

\* Data validation

\* Serverless architecture

\* Scalable design



\---



\## 📁 Project Structure



```

lambda/         → Lambda function code  

docs/           → Report \& architecture  

screenshots/    → Output proof  

```



\---



\## ✅ Output



\* DynamoDB records ✔

\* S3 JSON files ✔

\* CloudWatch logs ✔



\---



\## 📎 Report



Full report available in `/docs`



\---



\## 👨‍💻 Author



Harshith



