from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date
from typing import Optional



class Jobtracker(BaseModel):
    id:int
    company:str
    role:str
    salary:float
    applied_date:date
    interview_status:str #selected/rejected/pending
    interview_date:Optional[date]=None
    job_offer:str #selected/rejected/pending

app=FastAPI()
@app.get('/')
def home():
    return {'welcome to job tracker system'}


applications=[
     {"id": 1, "company": "TCS", "role": "Data Analyst", "salary": 350000.0,
     "applied_date": date(2026, 5, 12), "interview_status": "selected",
     "interview_date": date(2026, 7, 23), "job_offer": "pending"},
 
    {"id": 2, "company": "Infosys", "role": "Systems Engineer", "salary": 330000.0,
     "applied_date": date(2026, 5, 14), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 3, "company": "Wipro", "role": "Project Engineer", "salary": 340000.0,
     "applied_date": date(2026, 5, 15), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 4, "company": "Cognizant", "role": "GenC - Data Analyst", "salary": 400000.0,
     "applied_date": date(2026, 5, 18), "interview_status": "selected",
     "interview_date": date(2026, 5, 25), "job_offer": "selected"},
 
    {"id": 5, "company": "Accenture", "role": "Associate Data Analyst", "salary": 450000.0,
     "applied_date": date(2026, 5, 20), "interview_status": "rejected",
     "interview_date": date(2026, 5, 28), "job_offer": "rejected"},
 
    {"id": 6, "company": "Capgemini", "role": "Analyst - Consultant", "salary": 420000.0,
     "applied_date": date(2026, 5, 22), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 7, "company": "HCLTech", "role": "Graduate Engineer Trainee", "salary": 360000.0,
     "applied_date": date(2026, 5, 25), "interview_status": "selected",
     "interview_date": date(2026, 7, 27), "job_offer": "pending"},
 
    {"id": 8, "company": "Tech Mahindra", "role": "Associate Software Engineer", "salary": 375000.0,
     "applied_date": date(2026, 5, 27), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 9, "company": "Mindtree", "role": "Data Analyst Trainee", "salary": 390000.0,
     "applied_date": date(2026, 5, 29), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 10, "company": "LTIMindtree", "role": "Business Analyst", "salary": 410000.0,
     "applied_date": date(2026, 6, 1), "interview_status": "selected",
     "interview_date": date(2026, 6, 8), "job_offer": "selected"},
 
    {"id": 11, "company": "Mphasis", "role": "Junior Data Analyst", "salary": 380000.0,
     "applied_date": date(2026, 6, 3), "interview_status": "rejected",
     "interview_date": date(2026, 6, 10), "job_offer": "rejected"},
 
    {"id": 12, "company": "Persistent Systems", "role": "Associate Analyst", "salary": 430000.0,
     "applied_date": date(2026, 6, 5), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 13, "company": "Hexaware", "role": "Data Science Intern", "salary": 300000.0,
     "applied_date": date(2026, 6, 6), "interview_status": "selected",
     "interview_date": date(2026, 7, 24), "job_offer": "pending"},
 
    {"id": 14, "company": "Zoho", "role": "Product Analyst", "salary": 500000.0,
     "applied_date": date(2026, 6, 8), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 15, "company": "Deloitte", "role": "Business Technology Analyst", "salary": 550000.0,
     "applied_date": date(2026, 6, 10), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 16, "company": "EY GDS", "role": "Data Analyst", "salary": 460000.0,
     "applied_date": date(2026, 6, 12), "interview_status": "selected",
     "interview_date": date(2026, 6, 19), "job_offer": "selected"},
 
    {"id": 17, "company": "KPMG", "role": "Analyst - Data & Analytics", "salary": 470000.0,
     "applied_date": date(2026, 6, 13), "interview_status": "rejected",
     "interview_date": date(2026, 6, 20), "job_offer": "rejected"},
 
    {"id": 18, "company": "PwC", "role": "Associate - Analytics", "salary": 480000.0,
     "applied_date": date(2026, 6, 15), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 19, "company": "Genpact", "role": "Process Associate - Analytics", "salary": 320000.0,
     "applied_date": date(2026, 6, 17), "interview_status": "selected",
     "interview_date": date(2026, 7, 27), "job_offer": "pending"},
 
    {"id": 20, "company": "Fractal Analytics", "role": "Trainee Data Analyst", "salary": 500000.0,
     "applied_date": date(2026, 6, 18), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 21, "company": "Mu Sigma", "role": "Decision Scientist Trainee", "salary": 480000.0,
     "applied_date": date(2026, 6, 20), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 22, "company": "Amazon", "role": "Data Associate", "salary": 600000.0,
     "applied_date": date(2026, 6, 21), "interview_status": "rejected",
     "interview_date": date(2026, 6, 27), "job_offer": "rejected"},
 
    {"id": 23, "company": "Flipkart", "role": "Business Analyst Intern", "salary": 350000.0,
     "applied_date": date(2026, 6, 22), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 24, "company": "Swiggy", "role": "Data Analyst - Ops", "salary": 550000.0,
     "applied_date": date(2026, 6, 23), "interview_status": "selected",
     "interview_date": date(2026, 7, 30), "job_offer": "pending"},
 
    {"id": 25, "company": "Zomato", "role": "Analyst - Growth", "salary": 520000.0,
     "applied_date": date(2026, 6, 24), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 26, "company": "PhonePe", "role": "Data Analyst", "salary": 580000.0,
     "applied_date": date(2026, 6, 25), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 27, "company": "Paytm", "role": "Junior Analyst", "salary": 400000.0,
     "applied_date": date(2026, 6, 26), "interview_status": "rejected",
     "interview_date": date(2026, 7, 22), "job_offer": "rejected"},
 
    {"id": 28, "company": "Byju's", "role": "Data Analyst", "salary": 380000.0,
     "applied_date": date(2026, 6, 27), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 29, "company": "Meesho", "role": "Business Analyst", "salary": 560000.0,
     "applied_date": date(2026, 6, 28), "interview_status": "selected",
     "interview_date": date(2026, 7, 4), "job_offer": "selected"},
 
    {"id": 30, "company": "Deloitte USI", "role": "Analyst - Data Engineering", "salary": 490000.0,
     "applied_date": date(2026, 6, 29), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 31, "company": "IBM", "role": "Data Analyst - Entry Level", "salary": 450000.0,
     "applied_date": date(2026, 6, 30), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 32, "company": "Oracle", "role": "Associate Consultant", "salary": 470000.0,
     "applied_date": date(2026, 7, 1), "interview_status": "selected",
     "interview_date": date(2026, 8, 3), "job_offer": "pending"},
 
    {"id": 33, "company": "SAP Labs", "role": "Data Analyst Intern", "salary": 500000.0,
     "applied_date": date(2026, 7, 2), "interview_status": "rejected",
     "interview_date": date(2026, 8, 1), "job_offer": "rejected"},
 
    {"id": 34, "company": "Dell Technologies", "role": "Junior Data Analyst", "salary": 460000.0,
     "applied_date": date(2026, 7, 3), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 35, "company": "Cisco", "role": "Associate Analyst", "salary": 480000.0,
     "applied_date": date(2026, 7, 4), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 36, "company": "Salesforce", "role": "Business Data Analyst", "salary": 520000.0,
     "applied_date": date(2026, 7, 5), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 37, "company": "ServiceNow", "role": "Associate Data Analyst", "salary": 510000.0,
     "applied_date": date(2026, 7, 6), "interview_status": "selected",
     "interview_date": date(2026, 8, 6), "job_offer": "pending"},
 
    {"id": 38, "company": "Randstad (Staffing)", "role": "Data Analyst - Contract", "salary": 300000.0,
     "applied_date": date(2026, 7, 7), "interview_status": "rejected",
     "interview_date": None, "job_offer": "rejected"},
 
    {"id": 39, "company": "Innovaccer", "role": "Junior Data Analyst", "salary": 470000.0,
     "applied_date": date(2026, 7, 8), "interview_status": "pending",
     "interview_date": None, "job_offer": "pending"},
 
    {"id": 40, "company": "CarDekho", "role": "Data Analyst", "salary": 400000.0,
     "applied_date": date(2026, 7, 9), "interview_status": "selected",
     "interview_date": date(2026, 7, 20), "job_offer": "pending"},
]

#first endpoint [all applications]

@app.get('/applications')
def get_applications():
    return applications



# second endpoint [get one application by company name]

@app.get('/application/{company_name}')
def get_application(company_name:str):
    for application in applications:
        if application['company'].lower()==company_name.lower():
            return application
    return {'no application found with that name'}



#third endpoint [adding new application]



@app.post('/applications')
def add_application(application:Jobtracker):
    for a in applications:
        if a['id']==application.id:
            return {'message':'there is someone who already exists with thi id'}
    applications.append(application.dict())
    return {'message':'Added successfully','applicaton':application}



# 4th end point [deleting an application]



@app.delete('/application/{id}')
def delete_application(id:int):
    for application in applications:
        if application['id'] == id:
            applications.remove(application)
            return {'application removed successfully'}
    return {'no application is found with this id'}




# 5th end point [checking whether any interview on that date]


@app.get('/applications/interview_date/{interview_date}')
def get_by_interview_date(interview_date: date):
    result = []
    for application in applications:
        if application['interview_date'] == interview_date:
            result.append(application)
    if result:
        return result
    return {'message': 'no interviews scheduled on this date'}



 #6th endpoint[changing status of the interview]

@app.put('/application/{company_name}/interview_status')
def change_status(company_name: str, new_status: str, interview_date: Optional[date] = None):
    for application in applications:
        if application['company'].lower() == company_name.lower():
            if new_status.lower() == 'selected' and interview_date is None:
                return {'message': 'interview_date is required when marking as selected'}
            application['interview_status'] = new_status
            if new_status.lower() == 'selected':
                application['interview_date'] = interview_date
            return {'message': 'Status updated successfully', 'application': application}
    return {'no application found with that company name'}




# 7th end point[changing status of the job offer]

@app.put('/application/{company_name}/job_status')
def change_status_(company_name: str, new_status: str):
    for application in applications:
        if application['company'].lower() == company_name.lower():
            application['job_offer'] = new_status
            return {'message':'Status updated successfully', 'application': application}
    return {'no application found with that company name'}







# 8th end point[how many job offer rejected,pending and selcted]


@app.get('/applications/job_offer')
def get_count():
    pending_count=0
    selected_count=0
    rejected_count=0
    for application in applications:
        if application['job_offer']=='pending':
            pending_count+=1
        elif application['job_offer']=='rejected':
            rejected_count+=1
        elif application['job_offer']=='selected':
            selected_count+=1
    return{
                'pending_offers':pending_count,
                'rejected_offers':rejected_count,
                'selected_offers':selected_count

            }






    
    

        