from typing import Dict

from io import BytesIO, StringIO

from azure.storage.filedatalake import DataLakeServiceClient, FileSystemClient
from azure.identity import ClientSecretCredential

# credential = ClientSecretCredential(tenant_id="278f9daa-f3ae-4f79-9891-b92f2dc4010c", 
#                                     client_id="f14eeaed-c28f-4810-8fc5-df895e9f40d6",
#                                     client_secret="nS88Q~lzNHu8Eo1A1EEvJoP5XaxCY1GoBy2RQbEO")

# service = DataLakeServiceClient(account_url="https://firstdatalakecdmr.dfs.core.windows.net/", credential=credential)

# cont_client = service.get_file_system_client("flight-aware-app")

# dir_client = cont_client.get_directory_client("data1")

class DataLakeClient:
    def __init__(self, credentials: Dict[str,str]) -> None:
        tenant_id : str = credentials.get("tenant_id", "")
        client_id : str = credentials.get("client_id", "")
        client_secret : str = credentials.get("client_secret", "")   
        account_url = credentials.get("account_url", "")
        
        self.account_url = account_url     
        self.credential = ClientSecretCredential(tenant_id=tenant_id, 
                                                 client_id=client_id, 
                                                 client_secret=client_secret)
    
    def _get_container_client(self, container_name : str) -> FileSystemClient:
        service = DataLakeServiceClient(account_url=self.account_url)
        return service.get_file_system_client(container_name)

    def upload_to_datalake(self, container_name: str, datalake_file_dir : str, buffer:StringIO | BytesIO):
        
        parts = datalake_file_dir.strip("/").split("/")
        container_name = parts[0]
        file_name = parts[-1]
        dir_name = "/".join(parts[1:-1])
        
        dir_client = self._get_container_client(container_name=container_name).get_directory_client(dir_name)
        
        file_client = dir_client.get_file_client(file = file_name)
        if isinstance(buffer, StringIO):
            content = buffer.getvalue().encode('utf-8')
        else:
        # Se asume que es un BytesIO o binario directamente
            content = buffer.getvalue()
            
        file_client.upload_data(content, overwrite=True)