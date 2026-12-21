"""Show why an ingestion worker can scale separately from an answer API."""


def workers_for(backlog, jobs_per_worker):
    return (backlog + jobs_per_worker - 1) // jobs_per_worker


def main():
    answer_requests_per_second = 240
    answer_capacity_per_instance = 80
    queued_documents = 53
    documents_per_worker = 20
    answer_instances = (
        answer_requests_per_second + answer_capacity_per_instance - 1
    ) // answer_capacity_per_instance
    ingestion_workers = workers_for(queued_documents, documents_per_worker)
    print(f"Answer API instances: {answer_instances}")
    print(f"Ingestion workers: {ingestion_workers}")
    print("Separate boundaries let each pool respond to its own workload.")


if __name__ == "__main__":
    main()
