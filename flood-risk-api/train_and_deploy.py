"""Azure ML: Training + Deployment Pipeline."""
from azure.ai.ml import MLClient
from azure.ai.ml.entities import (
    AmlCompute, Environment, CodeConfiguration,
    ManagedOnlineDeployment, ManagedOnlineEndpoint, Model
)
from azure.ai.ml import command
from azure.identity import DefaultAzureCredential
import os

# Connection
ml_client = MLClient(
    DefaultAzureCredential(),
    subscription_id=os.environ.get("AZURE_SUBSCRIPTION_ID", "e637478b-3bb1-4d34-aff1-33574cdf08b5"),
    resource_group_name="rg-ml-sensitive",
    workspace_name="ml-workspace-sensitive"
)

# Training Job
job = command(
    code="./",
    command="python data_gen.py && python model.py",
    environment="AzureML-sklearn-1.0-ubuntu20.04-py38-cpu@latest",
    compute="cpu-cluster",
    display_name="flood-risk-training"
)

returned_job = ml_client.jobs.create_or_update(job)
ml_client.jobs.stream(returned_job.name)
print(f"✅ Training Job: {returned_job.studio_url}")

# Register Model
model = Model(
    name="flood-risk-model",
    version="1",
    path="outputs/model/",
    description="XGBoost Flood Risk Model"
)
ml_client.models.create_or_update(model)

# Create Endpoint
endpoint = ManagedOnlineEndpoint(
    name="flood-risk-endpoint",
    description="Flood Risk Scoring API"
)
ml_client.online_endpoints.begin_create_or_update(endpoint).result()

# Deploy
deployment = ManagedOnlineDeployment(
    name="prod",
    endpoint_name="flood-risk-endpoint",
    model="flood-risk-model:1",
    environment="AzureML-sklearn-1.0-ubuntu20.04-py38-cpu@latest",
    instance_type="Standard_DS3_v2",
    instance_count=1
)
ml_client.online_deployments.begin_create_or_update(deployment).result()

print(f"🌐 Endpoint: {endpoint.scoring_uri}")