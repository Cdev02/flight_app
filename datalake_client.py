from typing import Dict

from io import BytesIO, StringIO

from azure.storage.filedatalake import DataLakeServiceClient, FileSystemClient
from azure.identity import ClientSecretCredential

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