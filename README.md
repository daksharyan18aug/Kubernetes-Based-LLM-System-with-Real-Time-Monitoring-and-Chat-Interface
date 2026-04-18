# Kubernetes-Based LLM System with Real-Time Monitoring and Chat Interface

Deploy Mistral 7B open-source LLM on Kubernetes with Grafana monitoring and a Streamlit chatbot UI. Sponsored by DrDroid.

## Stack
- Kubernetes (Docker Desktop)
- Ollama (LLM runtime)
- Mistral 7B (Open source model)
- Grafana + Prometheus (Monitoring)
- Streamlit (Chatbot UI)
- Python

## Project Structure
- k8s/         Kubernetes YAML manifests
- chatbot/      Streamlit chatbot UI
- benchmark/    Mistral vs Claude benchmark script

## Quick Start
1. kubectl apply -f k8s/ollama.yaml
2. kubectl exec -n llm deployment/ollama -- ollama pull mistral
3. kubectl port-forward svc/ollama-service 11434:11434 -n llm
4. cd chatbot && python -m streamlit run app.py

## Monitoring
helm install monitoring prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace
kubectl port-forward svc/monitoring-grafana 3000:80 -n monitoring

## Sponsored by DrDroid
