"""Separate gateway routing from downstream document authorization."""


def gateway_route(request, routes):
    if not request.get("authenticated"):
        return None, "401 unauthenticated"
    service = routes.get(request["path"])
    if service is None:
        return None, "404 route not found"
    return service, None


def document_service(request, permissions):
    document_id = request["path"].split("/")[-1]
    if request["user"] not in permissions.get(document_id, set()):
        return "403 document access denied"
    return "200 document returned"


def main():
    routes = {"/profile": "profile-service", "/documents/doc-3": "document-service"}
    permissions = {"doc-3": {"learner-1"}}
    for user in ("learner-1", "learner-2"):
        request = {
            "path": "/documents/doc-3",
            "user": user,
            "authenticated": True,
        }
        service, error = gateway_route(request, routes)
        if error:
            response = error
        elif service == "document-service":
            response = document_service(request, permissions)
        else:
            response = f"200 routed to {service}"
        print(user, "gateway route:", service, "response:", response)


if __name__ == "__main__":
    main()
