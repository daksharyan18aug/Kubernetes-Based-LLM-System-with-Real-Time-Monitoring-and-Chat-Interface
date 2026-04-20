# Kubernetes-Based LLM System with Real-Time Monitoring and Chat Interface

Deploy Mistral 7B open-source LLM on Kubernetes with Grafana monitoring and a Streamlit chatbot UI. 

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

<img width="2260" height="1462" alt="Screenshot 2026-04-17 021214" src="https://github.com/user-attachments/assets/c7c1cd20-fcce-438a-8a47-777bf1e8663b" />
<img width="2219" height="1450" alt="Screenshot 2026-04-17 021240" src="https://github.com/user-attachments/assets/0fc439fd-c8d1-4434-8b3e-d0b1b8ce9157" />
<img width="2190" height="1379" alt="Screenshot 2026-04-17 021309" src="https://github.com/user-attachments/assets/9b543c7d-942e-406e-aa76-4a5b97772718" />

