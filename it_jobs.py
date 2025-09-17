job_title_synonyms = {
    "data scientist": ["data scientist", "ml engineer", "machine learning engineer", "ai engineer", "artificial intelligence engineer"],
    "data analyst": ["data analyst", "bi analyst", "business intelligence analyst", "reporting analyst"],
    "system administrator": ["system administrator", "sysadmin", "systems admin", "it administrator", "systems administrator"],
    "network administrator": ["network administrator", "network admin", "network specialist"],
    "database administrator": ["database administrator", "dba", "db admin", "database manager"],
    "web developer": ["web developer", "web programmer", "web designer", "frontend developer", "backend developer", "full stack developer"],
    "information security analyst": ["information security analyst", "security analyst", "cybersecurity analyst", "infosec analyst"],
    "it support specialist": ["it support specialist", "technical support", "help desk technician", "it technician"],
    "cloud engineer": ["cloud engineer", "cloud architect", "cloud developer", "cloud specialist"],
    "devops engineer": ["devops engineer", "devops specialist", "automation engineer", "site reliability engineer", "sre"],
    "business analyst": ["business analyst", "ba", "it business analyst", "business systems analyst", "systems analyst"],
    "project manager": ["project manager", "it project manager", "program manager", "pm", "it program manager", "project lead"],
    "product manager": ["product manager", "pm", "product owner"],
    "quality assurance engineer": ["quality assurance engineer", "qa engineer", "qa analyst", "software tester", "test engineer"],
    "technical support engineer": ["technical support engineer", "support engineer", "technical support", "it support", "help desk technician", "it support engineer"],
    "network engineer": ["network engineer", "network architect", "network specialist"],
    "systems analyst": ["systems analyst", "system analyst", "it analyst"],
    "software architect": ["software architect", "solutions architect", "application architect", "enterprise architect", "technical architect"],
    "mobile application developer": ["mobile application developer", "app developer", "android developer", "ios developer", "mobile developer"],
    "cybersecurity specialist": ["cybersecurity specialist", "cybersecurity analyst", "security specialist", "security engineer", "ethical hacker", "pentester", "penetration tester"],
    "it consultant": ["it consultant", "technology consultant", "it advisor"],
    "it manager": ["it manager", "information technology manager", "technology manager"],
    "technical writer": ["technical writer", "documentation specialist", "content writer", "technical documentation writer", "content developer", "documentation writer"],
    "release manager": ["release manager", "deployment manager", "delivery manager", 'deployment',],
    "scrum master": ["scrum master", "agile coach", "agile specialist"],
    "cloud architect": ["cloud architect", "cloud infrastructure architect", "solutions architect", "enterprise architect"],
    "machine learning engineer": ["machine learning engineer", "ml engineer", "ai engineer", "deep learning engineer"],
    "pen tester": ["pen tester", "penetration tester", "security tester", "ethical hacker"],
    "devops specialist": ["devops specialist", "automation engineer", "infrastructure engineer"],
    "big data engineer": ["big data engineer", "data engineer", "etl developer", "data pipeline engineer"],
    "crm developer": ["crm developer", "customer relationship management developer"],
    "it trainer": ["it trainer", "technology trainer", "it educator", "technical trainer"],
    "it director": ["it director", "information technology director", "technology director"],
    "cio": ["cio", "chief information officer", "it executive"],
    "cto": ["cto", "chief technology officer", "technology executive"],
    "testing engineer": ["testing engineer", "qa engineer", "quality assurance engineer", "test engineer", 'qa'],
    "webmaster": ["webmaster", "web master", "web administrator", "web manager"],
    "process flow analyst": ["process flow analyst", "business process analyst", 'process flow'],
    "software developer": ["software developer", "application developer",  "programmer", "developer"],
    "associate technical": ["associate technical", "technical associate", "senior technical associate"],
    "analytics manager": ["analytics manager", "data manager", "data analytics manager"],
    "search engine optimization specialist": ["search engine optimization specialist", "seo specialist", "seo expert"],
    "erp consultant": ["erp consultant", "enterprise resource planning consultant", 'erp', 'enterprise resource planning'],
    "service maintenance engineer": ["service maintenance engineer", "maintenance engineer", "repair engineer"],
    "software engineer": ["software engineer", "swe"],
    "team lead": ["team lead", "technical lead", "project lead"],
    "solution architect": ["solution architect", "enterprise architect", "cloud architect"],
    "ux designer": ["ux designer", "ux/ui designer", "user experence designer", "user interface designer"],
    "ui designer": ["ui designer", "ux designer", "ux/ui designer", 'ui', 'ux'],
}

# Function to match job title
def extract_job_title(job_link):
    # Extract the job title from the link
    job_title = job_link.split("view/")[1].split("-at-")[0].replace("-", " ").lower()

    # Match the extracted title with IT job titles and synonyms
    for title, synonyms in job_title_synonyms.items():
        if any(synonym in job_title for synonym in synonyms):
            return title
    return None  # Return None if no match is found
