from ninja import NinjaAPI

api = NinjaAPI(title="Soccer League Tables")

api.add_router("/bund", "core.api.router")