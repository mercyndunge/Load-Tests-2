from locust import HttpUser, task, constant, between
import json
import requests
from datetime import datetime, timedelta
from random import choice, randint, sample

class MyUserClass(HttpUser):
    
    host = "https://staging-api.toladata.io"

    # Wait between 1 and 5 seconds between tasks
    wait_time = between(1, 5)  
    
    def on_start(self):
        self.client.headers.update({"Authorization": "Token 6116cf7bbcf32346122c178f160a0f5113f0a7e2"})
        self.client.verify = False  


    @task
    def create_indicator(self):
        indicator_data = {
        "name": "Stress Indicator 2",
        "format": "numeric",
        "direction": "increasing",
        "actual_formula": "sum",
        "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/7b6883ee-ecbb-4d4e-b460-507d35f1118e/"],
        }
        
        self.client.post("/api/indicator/", data=indicator_data)
        

    # @task
    # def create_cdi(self):
    #     cdi_data = {
    #     "achieved": "10",
    #     "date_collected": "2025-06-13",
    #     "indicator": ["https://staging-api.toladata.io/api/indicator/3e0108ee-c552-41c4-8dc6-335ee5dc0e42/"],
    #     "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/7572b32d-15e0-48fa-85e3-4999b078dd37/"],
    #     }
        
    #     self.client.post("/api/collecteddata/", data=cdi_data)
  
  

    # @task
    # def submit_form(self):
    #         # Define possible values for the fields
    #         regions = ["North", "East", "West", "South"]
    #         countries = ["Libya", "Egypt", "Tunisia", "Botswana", "Namibia", "Swaziland", 
    #                     "Ghana", "Liberia", "Togo", "Burundi", "Ethiopia", "Congo"]

    #         # Generate a random date within the last 5 years
    #         start_date = datetime.now() - timedelta(days=5 * 365)  # 5 years ago
    #         random_date = start_date + timedelta(days=randint(0, 5 * 365))  # Random date within the range
    #         random_date_str = random_date.strftime("%Y-%m-%d")  # Format as "YYYY-MM-DD"

    #         # Generate random data
    #         form_data = {
    #             "form_uuid": "0a7df21c-ff56-4d83-abb3-a9b0a3e21a14",
    #             "data": {
    #                 "Name": f"User{randint(1, 1000)}",  # Random name
    #                 "Date of registration": random_date_str,  # Random date
    #                 "Region": choice(regions),  # Randomly select one region
    #                 "Country": sample(countries, randint(1, len(countries))),  # Randomly select 1 to all countries
    #                 "Population": randint(100, 10000)  # Random population number
    #             }
    #         }

    #         # Set headers
    #         headers = {"Content-Type": "application/json"}

    #         # Submit the form
    #         self.client.post(
    #             "/api/tables/insertrow/",
    #             data=json.dumps(form_data),
    #             headers=headers
    #         )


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


    # @task
    # def edit_cdi_achieved(self):
    #  cdi_ids = ["3df54e6f-6d44-4b50-9842-9eb072ae9a01", "6510d711-d2db-454c-a862-891a2f313586", "9261b110-d117-4bee-bc59-b1d1c3c2eded"]  
    #  cdi_data = {
    #     "achieved": "50",
    #     "date_collected": "2025-05-29",
    #     "edit_date": "2024-05-29",
    #     "indicator": ["https://staging-api.toladata.io/api/indicator/0d8ccbe9-026d-4780-8bd3-438ef2b6234b/"],
    #     "workflowlevel1": ["https://staging-api.toladata.io/api/workflowlevel1/63cbd72c-bd6f-4d5f-914a-bda26186151a/"],
    
    # }
    #  for cdi_id in cdi_ids:
    #      self.client.put(f"/api/collecteddata/{cdi_id}/", data=cdi_data)

     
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
    


        
# @task
# def delete_cdi(self):
#     cdi_ids = ["3df54e6f-6d44-4b50-9842-9eb072ae9a01", "6510d711-d2db-454c-a862-891a2f313586", "9261b110-d117-4bee-bc59-b1d1c3c2eded"]
#     for cdi_id in cdi_ids:
#      self.client.DELETE(f"/api/collecteddata/")

        
        
        
        
        
        