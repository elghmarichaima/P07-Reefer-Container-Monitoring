# P07 – Early Warning for Reefer Containers

![Reefer Container](https://subzeroreefers.com/images/Blog%20page/blog_page_desktop/reefer_container_vs_dry_freight_cost.png)

## Project Description
This project focuses on early warning and temperature monitoring for refrigerated containers (reefer containers) using IoT data.

The system handles late, duplicated and out-of-order temperature messages to improve the reliability of temperature monitoring and anomaly detection.

## Objectives

- Simulate IoT temperature sensors.
- Collect temperature data from refrigerated containers.
- Handle late and out-of-order messages.
- Compare arrival-order processing with Event Time and Watermarks.
- Detect dangerous temperature conditions.
- Evaluate false alarms, missed alarms and processing latency.
- Deploy the application on Kubernetes.

## Technologies

- Python
- Docker
- Kubernetes
- MQTT
- PostgreSQL

## Project Architecture

The project is organized into the following components:

- `simulator/`: IoT temperature simulator.
- `ingestion/`: Data ingestion service.
- `processing/`: Stream processing methods.
- `alerts/`: Temperature alert service.
- `database/`: Database configuration.
- `experiments/`: Experimental scripts and results.
- `kubernetes/`: Kubernetes deployment files.
- `report/`: Scientific report.

## Team

- Member 1: [Chaimae EL GHMARI]
- Member 2: [Lamiae EL GHMARI]

## Project Status

Initial project setup.
