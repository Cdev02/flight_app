from azure.storage.filedatalake import DataLakeServiceClient
from azure.identity import ClientSecretCredential

credential = ClientSecretCredential(tenant_id="278f9daa-f3ae-4f79-9891-b92f2dc4010c", 
                                    client_id="f14eeaed-c28f-4810-8fc5-df895e9f40d6",
                                    client_secret="nS88Q~lzNHu8Eo1A1EEvJoP5XaxCY1GoBy2RQbEO")

service = DataLakeServiceClient(account_url="https://firstdatalakecdmr.dfs.core.windows.net/", credential=credential)

cont_client = service.get_file_system_client("flight-aware-app")

dir_client = cont_client.get_directory_client("data1")

class DataLakeClient:
    def __init__(self, credentials: dict) -> None:
        tenant_id = credentials.get("tenant_id")
        client_id = credentials.get("client_id")
        client_secret = credentials.get("client_secret")
        
        # tenant_id="278f9daa-f3ae-4f79-9891-b92f2dc4010c", 
        #                             client_id="f14eeaed-c28f-4810-8fc5-df895e9f40d6",
        #                             client_secret="nS88Q~lzNHu8Eo1A1EEvJoP5XaxCY1GoBy2RQbEO"
        
        self.credential = ClientSecretCredential(tenant_id=tenant_id, client_id=client_id, client_secret=client_secret)
    
    def _initialize_client(client: ClientSecretCredential, account_url: str):
        return DataLakeServiceClient(account_url=account_url)
    
    def get_container_client(self, container_name, account_url: str):
        #container_name = flight-aware-app
        service = self._initialize_client(account_url = account_url, credential = self.credential)
        return service.get_file_system_client(container_name)