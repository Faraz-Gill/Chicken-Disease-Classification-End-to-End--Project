# Chicken-Disease-Classification-End-to-End--Project
Implemented an end-to-end Deep Learning project using MLOps tools such as DVC, with automated deployment through GitHub Actions on both AWS and Azure cloud platforms


## Workflows
1. Update config.yaml
2. Update params.yaml
3. Update the entity
4. Update the configuration manager in src config
5. Update the components
6. Update the pipeline
7. Update the mainpy
8. Update the dvc.yaml
9. Update the api.py 
10. update the app.py

## **How to Run**

### **STEP 01: Clone the Repository**

```bash
git clone https://github.com/Faraz-Gill/Chicken-Disease-Classification-End-to-End--Project.git
```

### **STEP 02: Navigate to the Project Directory**

```bash
cd Chicken-Disease-Classification-End-to-End--Project
```

### **STEP 03: Create a Conda Environment**

```bash
conda create -n chicken python=3.10.22 -y
```

### **STEP 04: Activate the Conda Environment**

```bash
conda activate chicken
```

### Step 5: Install Requirements

```bash
pip install -r requirements.txt
```

### Step 6: Run the DVC Pipeline

```bash
dvc init
dvc repro
dvc dag
```

### Step 7: Start the FastAPI Server

```bash
python api.py
```

The API will be available at:

```text
http://localhost:8080
```

Swagger Documentation:

```text
http://localhost:8080/docs
```

### Step : Start the Streamlit Application
 
 Open a new terminal and run:

 ```bash
streamlit run app.py
 ```

 The Streamlit UI will be available at:

 ```text
 http://localhost: 8501
 ```

 ### Tensorboard 

 ```bash
tensorboard --logdir artifacts/prepare_callbacks/tensorboard-log-dir
 ```

 ## Project Workflow

```text
Data Ingestion
      ↓
Prepare Base Model
      ↓
Prepare Callbacks
      ↓
Training
      ↓
Evaluation
      ↓
Prediction Pipeline
      ↓
FastAPI
      ↓
Streamlit UI

```

## **AWS-CICD-Deployment-with-Github-Actions

### **Step 1: Login to AWS Console**
Login to your AWS Management Console.

### **Step 2: Create an IAM User for Deployment**

Create an IAM user with the following permissions:

#### **Required Access**

1. **EC2 Access**
    - EC2 (Elastic Compute Cloud) provides the virtual machine where the application will be deployed.

2. **ECR Access**
   - ECR (Elastic Container Registry) stores Docker images in AWS.

### **Deployment Workflow**

1. Build the Docker image from the source code.
2. Push the Docker image to Amazon ECR.
3. Launch an EC2 instance.
4. Pull the Docker image from ECR to EC2.
5. Run the Docker container on EC2.

---

### **IAM Policies**

Attach the following policies to the IAM user:

```text
AmazonEC2ContainerRegistryFullAccess
AmazonEC2FullAccess
```

---

### **Step 3: Create an Amazon ECR Repository**

Create an Amazon Elastic Container Registry (ECR) repository to store Docker images.

Save the ECR URI. It will look similar to:

```text
566373416292.dkr.ecr.us-east-1.amazonaws.com/chicken-disease-classification
```


---

### **Step 4: Launch an EC2 Instance**

Create an EC2 instance with:

- Ubuntu Operating System
- t2.medium (recommended)
- Open Security Groups:
  - Port 22 (SSH)
  - Port 80 (HTTP)
  - Port 8080 (FastAPI, optional)
  - Port 8501 (Streamlit, optional)

---

### **Step 5: Install Docker on EC2**

Connect to the EC2 instance and run:

```bash
sudo apt-get update -y
sudo apt-get upgrade -y
```


Install Docker:

```bash
curl -fsSL https://get.docker.com -o get-docker.sh

sudo sh get-docker.sh

sudo usermod -aG docker ubuntu

newgrp docker
```


Verify Docker installation:

```bash
docker --version
```

---

### **Step 6: Configure EC2 as a Self-Hosted GitHub Runner**

Go to:

```text
GitHub Repository
→ Settings
→ Actions
→ Runners
→ New Self-hosted Runner
```

Follow the commands provided by GitHub on the EC2 terminal.


### **Step 7: Configure GitHub Secrets**

Add the following secrets in:

```text
Repository Settings
→ Secrets and Variables
→ Actions
```

```text
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
AWS_REGION
AWS_ECR_LOGIN_URI
ECR_REPOSITORY_NAME
```

Example:

```text
AWS_REGION=us-east-1
ECR_REPOSITORY_NAME=chicken-disease-classification
```

---


### **Step 8: Create GitHub Actions Workflow**

Create:

```text
.github/workflows/main.yaml
```

This workflow will:

1. Build the Docker image.
2. Push the Docker image to ECR.
3. Pull the latest image on EC2.
4. Run the Docker container.

---


### **CI/CD Architecture**

```text
GitHub Repository
        │
        ▼
GitHub Actions
        │
        ▼
Build Docker Image
        │
        ▼
Push Image to AWS ECR
        │
        ▼
AWS EC2 Instance
        │
        ▼
Pull Docker Image
        │
        ▼
Run Docker Container
        │
        ▼
Application Deployment
```

# **Azure CI/CD Deployment with GitHub Actions**

## **Deployment Architecture**

```text
GitHub Repository
        │
        ▼
GitHub Actions
        │
        ▼
Build Docker Image
        │
        ▼
Push Image to Azure Container Registry (ACR)
        │
        ▼
Azure Web App
        │
        ▼
Pull Docker Image
        │
        ▼
Run Application
```

---

## **Deployment Steps**

### **Step 1: Build the Docker Image**

Run the following command from the project root:

```bash
docker build -t chickenapp.azurecr.io/chicken:latest .
```

---

### **Step 2: Login to Azure Container Registry (ACR)**

```bash
docker login chickenapp.azurecr.io
```

Enter your Azure Container Registry credentials when prompted.

---

### **Step 3: Push the Docker Image to ACR**

```bash
docker push chickenapp.azurecr.io/chicken:latest
```

This uploads the Docker image to Azure Container Registry.

---

### **Step 4: Create an Azure Web App**

Create an Azure Web App configured to use Docker containers.

Configure:

- Resource Group
- App Service Plan
- Web App Name
- Container Settings

---

### **Step 5: Deploy the Docker Image**

Configure the Azure Web App to pull the image from ACR:

```text
chickenapp.azurecr.io/chicken:latest
```

Azure Web App will:

1. Pull the latest Docker image from Azure Container Registry.
2. Start the container.
3. Expose the application through the Web App URL.

---

## **GitHub Actions Workflow**

The CI/CD pipeline performs the following:

1. Checkout source code.
2. Build Docker image.
3. Login to Azure Container Registry.
4. Push Docker image to ACR.
5. Deploy the latest image to Azure Web App.

---

## **Required GitHub Secrets**

Add the following secrets in:

```text
Repository Settings
→ Secrets and Variables
→ Actions
```

```text
AZURE_CLIENT_ID
AZURE_CLIENT_SECRET
AZURE_TENANT_ID
AZURE_SUBSCRIPTION_ID
AZURE_CONTAINER_REGISTRY
AZURE_CONTAINER_REGISTRY_USERNAME
AZURE_CONTAINER_REGISTRY_PASSWORD
```



