from locust import HttpUser, task, between

class MyUserClass(HttpUser):
    host = "https://staging-api.toladata.io"
    

    def on_start(self):
        
        self.client.headers.update({'Authorization': 'Token 6116cf7bbcf32346122c178f160a0f5113f0a7e2'})

    @task
    def hit_indicators(self):
        self.client.get("/api/indicator/" )
        self.client.verify = False  
        

    @task
    def create_indicator(self):
        indicator_data = {
        "name": "Locust indicator A",
        "format": "numeric",
        "direction": "increasing",
        "actual_formula": "sum",
        "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/510263e6-607b-4259-917a-3c49db2a2255/"]
        }
        
        self.client.post("/api/indicator/", data=indicator_data)
        self.client.verify = False  

    # @task
    # def add_nonaggindicator_to_agg(self):
    #      indicator_data = {
    #     "url": "https://staging-api.toladata.io/api/indicator/93c02df4-4d7e-40a3-9985-f12ff1314348/",
    #     "actual_formula": "sum",
    #     "actuals": "null",
    #     "aggregated": "true",
    #     "aggregated_indicator": "[{id: 1556},]",
    #     "create_date": "2024-05-23T18:01:22.942886+02:00",
    #     "created_by": "https://staging-api.toladata.io/api/users/107/",
    #     "direction": "increasing",
    #     "format": "numeric",
    #     "indicator_uuid": "93c02df4-4d7e-40a3-9985-f12ff1314348",
    #     "name": "Locust Non-agg",
    #     "is_creator": "true",
    #     "approval_active": "false",
    #     "approval_deviating": "false",
    #     "workflowlevel1": "[https://staging-api.toladata.io/api/workflowlevel1/dc0efc61-2242-4d8b-b1e8-e63bcf07f5ad/]"

    # }
    #      self.client.patch("/api/indicator/93c02df4-4d7e-40a3-9985-f12ff1314348/", data=indicator_data)
    #      self.client.verify = False  

#     @task
#     def create_autopullrule(self):
#         autopull_data = {
#             "column_name": "Datum_Training",
#             "create_date": "2024-05-21T15:36:36.800824+02:00",
#             "created_by": "https://demo-api.toladata.io/api/users/107/",
#             "cumulation_logic": "first_entry_to_end_of_period",
#             "date_column": "Datum_Training",
#             "date_format": "yyyy-mm-dd",
#             "formula": "count",
#             "frequency": "https://staging-api.toladata.io/api/reportingperiodset/91989433-8258-42d2-bbd2-db4c672471e1/",
#             "is_creator": "true",
#             "is_range": "false",
#             "source": "standard",
#             "name":  "Rule A",
#             "period_set_name":  "Annual",
#             "period_set_type": "standard",
#             "table_uuid": "256fa8c1-244b-4aaf-afbb-4e3fd414c3f9",
#             "indicator": ["https://staging-api.toladata.io/api/indicator/f2cc812b-bcb5-4f0e-b182-e4ed878792ce/"],
#             "workflowlevel1": ["https://demo-api.toladata.io/api/workflowlevel1/63cbd72c-bd6f-4d5f-914a-bda26186151a"],
#         }
            

#         self.client.post("/api/autopullrule/", data=autopull_data)
#         self.client.verify = False

    # @task
    # def create_cdi(self):
    #     cdi_data = {
    #     "achieved": "200",
    #     "date_collected": "2024-05-29",
    #     "indicator": ["https://staging-api.toladata.io/api/indicator/cc56ad81-61b5-46d1-b199-c83216c021f3/"],
    #     "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/63cbd72c-bd6f-4d5f-914a-bda26186151a/"],
    #    }
        
    #     self.client.post("/api/collecteddata/", data=cdi_data)

       
    #     self.client.verify = False   

    # @task
    # def edit_cdi_achieved(self):
    #  cdi_ids = ["12341e51-3856-47bc-931b-f15ebb009a3e", "943cb058-f519-488e-90ac-7513dc94f5a2", "80fcc461-ab8b-40f4-85a1-8ec3c497a165"]  
    #  cdi_data = {
    #     "achieved": "65",
    #     "date_collected": "2025-05-23",
    #     "edit_date": "2024-05-24",
    #     "indicator": ["https://staging-api.toladata.io/api/indicator/b6e34122-0c08-4e7a-9981-d866836fc9ae/"],
    #     "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/dc0efc61-2242-4d8b-b1e8-e63bcf07f5ad/"],
    
    # }
    #  for cdi_id in cdi_ids:
    #      self.client.put(f"/api/collecteddata/{cdi_id}/", data=cdi_data)
    #      self.client.verify = False
     
    # @task
    # def change_total_actuals_formula(self):
    #   indicator_id = "<indicator_id>"
    #   indicator_data = {
    #     "actual_formula": "avg", 
    #     "direction": "increasing",
    #     "format": "numeric",
    #     "name": "Locust indicator 2",
    #     "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/dc0efc61-2242-4d8b-b1e8-e63bcf07f5ad/"],
    # }
    #   self.client.patch(f"/api/indicator/b6e34122-0c08-4e7a-9981-d866836fc9ae/", data=indicator_data)
    #   self.client.verify = False  
     
         # @task
    # def delete_cdi(self):
    #     cdi_id = "f6356f4d-9241-4519-963f-294682e3e044"
    #     cdi_id = "0ab2b059-a105-49b8-b9c8-1db609656b5f"
    #     cdi_id = "bd8de62f-262c-4bf4-a9f7-5c465fea8222"
        
    #     # Send a DELETE request to delete the CDI
    #     self.client.delete(f"/api/collecteddata/{cdi_id}")

    #     # Disable SSL verification
    #     self.client.verify = False 
        
        
        
        
        