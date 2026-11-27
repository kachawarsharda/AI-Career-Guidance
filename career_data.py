CAREERS = {
    "Python Developer": {
        "skills": [
            "python", "flask", "django",
            "sql", "git", "api"
        ],
        "description": "Develop applications using Python Flask Django SQL APIs"
    },

    "Data Scientist": {
        "skills": [
            "python", "machine learning",
            "statistics", "pandas",
            "numpy", "sql"
        ],
        "description": "Analyze data using Python machine learning statistics pandas numpy"
    },

    "AI Engineer": {
        "skills": [
            "python", "machine learning",
            "deep learning", "tensorflow",
            "pytorch", "nlp"
        ],
        "description": "Build artificial intelligence deep learning NLP models using Python"
    },

    "Web Developer": {
        "skills": [
            "html", "css", "javascript",
            "python", "flask", "sql"
        ],
        "description": "Develop websites using HTML CSS JavaScript Python Flask SQL"
    },

    "Cybersecurity Analyst": {
        "skills": [
            "networking", "linux",
            "python", "security",
            "cryptography", "sql"
        ],
        "description": "Analyze network security Linux cryptography Python cybersecurity"
    },

    "Cloud Engineer": {
        "skills": [
            "python", "aws", "azure",
            "docker", "linux", "networking"
        ],
        "description": "Build cloud infrastructure using AWS Azure Docker Linux Python"
    }
}

COURSES = {
    "python": "Python Programming Course",
    "flask": "Flask Web Development",
    "django": "Django Development",
    "machine learning": "Machine Learning Fundamentals",
    "deep learning": "Deep Learning Specialization",
    "tensorflow": "TensorFlow for Beginners",
    "pytorch": "PyTorch Fundamentals",
    "nlp": "Natural Language Processing",
    "statistics": "Statistics for Data Science",
    "pandas": "Data Analysis with Pandas",
    "numpy": "Numerical Computing with NumPy",
    "sql": "SQL Database Development",
    "html": "HTML Web Development",
    "css": "CSS Styling",
    "javascript": "JavaScript Programming",
    "git": "Git and GitHub",
    "api": "REST API Development",
    "networking": "Computer Networking",
    "linux": "Linux Administration",
    "security": "Cybersecurity Fundamentals",
    "cryptography": "Introduction to Cryptography",
    "aws": "AWS Cloud Practitioner",
    "azure": "Microsoft Azure Fundamentals",
    "docker": "Docker and Containers"
}


# ==========================================
# COMPANY RECOMMENDATION MODULE
# ==========================================


# ==========================================
# ALL COMPANIES - UNIQUE COMPANY DATABASE
# ==========================================

ALL_COMPANIES = [

    {
        "name": "TCS",
        "roles": ["Python Developer", "Data Analyst", "Cloud Engineer"],
        "careers": ["Python Developer", "Data Scientist", "Cloud Engineer"],
        "skills": ["python", "sql", "aws", "git"],
        "link": "https://www.tcs.com/careers"
    },

    {
        "name": "Infosys",
        "roles": ["Software Developer", "Data Analyst"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "java"],
        "link": "https://www.infosys.com/careers/"
    },

    {
        "name": "Wipro",
        "roles": ["Python Developer", "Cloud Engineer", "Security Analyst"],
        "careers": ["Python Developer", "Cloud Engineer", "Cybersecurity Analyst"],
        "skills": ["python", "aws", "linux", "security"],
        "link": "https://careers.wipro.com/"
    },

    {
        "name": "Accenture",
        "roles": ["Application Developer", "Data Engineer", "Cloud Engineer"],
        "careers": ["Python Developer", "Data Scientist", "Cloud Engineer"],
        "skills": ["python", "sql", "aws", "docker"],
        "link": "https://www.accenture.com/in-en/careers"
    },

    {
        "name": "IBM",
        "roles": ["AI Engineer", "Data Scientist", "Security Analyst"],
        "careers": ["AI Engineer", "Data Scientist", "Cybersecurity Analyst"],
        "skills": ["python", "machine learning", "sql", "security"],
        "link": "https://www.ibm.com/careers"
    },

    {
        "name": "Google",
        "roles": ["Software Engineer", "AI Engineer", "Cloud Engineer"],
        "careers": ["Python Developer", "AI Engineer", "Cloud Engineer"],
        "skills": ["python", "machine learning", "cloud", "sql"],
        "link": "https://careers.google.com/"
    },

    {
        "name": "Microsoft",
        "roles": ["Software Engineer", "AI Engineer", "Azure Engineer"],
        "careers": ["Python Developer", "AI Engineer", "Cloud Engineer"],
        "skills": ["python", "azure", "machine learning", "sql"],
        "link": "https://careers.microsoft.com/"
    },

    {
        "name": "Amazon",
        "roles": ["Software Developer", "Data Scientist", "Cloud Engineer"],
        "careers": ["Python Developer", "Data Scientist", "Cloud Engineer"],
        "skills": ["python", "aws", "sql", "machine learning"],
        "link": "https://www.amazon.jobs/"
    },

    {
        "name": "Capgemini",
        "roles": ["Full Stack Developer", "Data Engineer"],
        "careers": ["Web Developer", "Data Scientist"],
        "skills": ["html", "css", "javascript", "python", "sql"],
        "link": "https://www.capgemini.com/in-en/careers/"
    },

    {
        "name": "Cognizant",
        "roles": ["Software Developer", "Data Analyst"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "javascript"],
        "link": "https://careers.cognizant.com/"
    },

    {
        "name": "HCLTech",
        "roles": ["Software Developer", "Cloud Engineer"],
        "careers": ["Python Developer", "Cloud Engineer"],
        "skills": ["python", "aws", "azure", "linux"],
        "link": "https://www.hcltech.com/careers"
    },

    {
        "name": "Tech Mahindra",
        "roles": ["Web Developer", "Software Engineer"],
        "careers": ["Web Developer", "Python Developer"],
        "skills": ["html", "css", "javascript", "python"],
        "link": "https://careers.techmahindra.com/"
    },

    {
        "name": "Oracle",
        "roles": ["Database Developer", "Cloud Engineer"],
        "careers": ["Python Developer", "Cloud Engineer"],
        "skills": ["sql", "python", "cloud", "java"],
        "link": "https://careers.oracle.com/"
    },

    {
        "name": "Adobe",
        "roles": ["Software Engineer", "Machine Learning Engineer"],
        "careers": ["Python Developer", "AI Engineer"],
        "skills": ["python", "machine learning", "javascript"],
        "link": "https://careers.adobe.com/"
    },

    {
        "name": "Salesforce",
        "roles": ["Software Engineer", "Cloud Developer"],
        "careers": ["Python Developer", "Cloud Engineer"],
        "skills": ["python", "sql", "cloud", "javascript"],
        "link": "https://careers.salesforce.com/"
    },

    {
        "name": "NVIDIA",
        "roles": ["AI Engineer", "Deep Learning Engineer"],
        "careers": ["AI Engineer", "Data Scientist"],
        "skills": ["python", "deep learning", "pytorch", "tensorflow"],
        "link": "https://www.nvidia.com/en-us/about-nvidia/careers/"
    },

    {
        "name": "Intel",
        "roles": ["Software Engineer", "AI Engineer"],
        "careers": ["Python Developer", "AI Engineer"],
        "skills": ["python", "machine learning", "linux"],
        "link": "https://jobs.intel.com/"
    },

    {
        "name": "Cisco",
        "roles": ["Network Security Engineer", "Software Engineer"],
        "careers": ["Cybersecurity Analyst", "Python Developer"],
        "skills": ["networking", "linux", "security", "python"],
        "link": "https://jobs.cisco.com/"
    },

    {
        "name": "SAP",
        "roles": ["Cloud Developer", "Software Developer"],
        "careers": ["Cloud Engineer", "Python Developer"],
        "skills": ["python", "sql", "cloud", "java"],
        "link": "https://jobs.sap.com/"
    },

    {
        "name": "Deloitte",
        "roles": ["Cybersecurity Analyst", "Data Analyst"],
        "careers": ["Cybersecurity Analyst", "Data Scientist"],
        "skills": ["security", "python", "sql", "networking"],
        "link": "https://www.deloitte.com/global/en/careers.html"
    },

    {
        "name": "LTIMindtree",
        "roles": ["Software Developer", "Cloud Engineer"],
        "careers": ["Python Developer", "Cloud Engineer"],
        "skills": ["python", "aws", "sql", "docker"],
        "link": "https://www.ltimindtree.com/careers/"
    },

    {
        "name": "Persistent Systems",
        "roles": ["Python Developer", "Data Engineer"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "machine learning"],
        "link": "https://www.persistent.com/careers/"
    },

    {
        "name": "Mphasis",
        "roles": ["Software Developer", "Cloud Engineer"],
        "careers": ["Python Developer", "Cloud Engineer"],
        "skills": ["python", "aws", "sql"],
        "link": "https://www.mphasis.com/home/careers.html"
    },

    {
        "name": "Coforge",
        "roles": ["Python Developer", "Data Engineer"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "machine learning"],
        "link": "https://www.coforge.com/careers"
    },

    {
        "name": "Zoho",
        "roles": ["Web Developer", "Software Developer"],
        "careers": ["Web Developer", "Python Developer"],
        "skills": ["javascript", "html", "css", "python", "sql"],
        "link": "https://www.zoho.com/careers/"
    },

    {
        "name": "Freshworks",
        "roles": ["Software Engineer", "Frontend Developer"],
        "careers": ["Web Developer", "Python Developer"],
        "skills": ["javascript", "html", "css", "python"],
        "link": "https://www.freshworks.com/company/careers/"
    },

    {
        "name": "Atlassian",
        "roles": ["Software Engineer", "Data Engineer"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "git"],
        "link": "https://www.atlassian.com/company/careers"
    },

    {
        "name": "Red Hat",
        "roles": ["Linux Engineer", "Cloud Engineer"],
        "careers": ["Cloud Engineer", "Cybersecurity Analyst"],
        "skills": ["linux", "python", "docker", "networking"],
        "link": "https://www.redhat.com/en/jobs"
    },

    {
        "name": "Dell Technologies",
        "roles": ["Cloud Engineer", "Software Engineer"],
        "careers": ["Cloud Engineer", "Python Developer"],
        "skills": ["python", "aws", "linux", "sql"],
        "link": "https://jobs.dell.com/"
    },

    {
        "name": "Hexaware",
        "roles": ["Python Developer", "Data Analyst"],
        "careers": ["Python Developer", "Data Scientist"],
        "skills": ["python", "sql", "machine learning"],
        "link": "https://hexaware.com/careers/"
    }
]


# ==========================================
# COMPANY DATABASE FOR CAREER RECOMMENDATIONS
# ==========================================

COMPANIES = {}

for company in ALL_COMPANIES:

    for career in company["careers"]:

        COMPANIES.setdefault(career, []).append({
            "name": company["name"],
            "role": company["roles"][0],
            "skills": company["skills"],
            "link": company["link"]
        })

