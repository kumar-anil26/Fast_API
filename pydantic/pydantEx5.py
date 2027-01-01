class Pagination:
    def __init__(self, page: int = 1, limit: int = 10):
        self.page = page
        self.limit = limit

    def __call__(self):
        return {
            "page": self.page,
            "limit": self.limit
        }

pagination = Pagination()
print(pagination())