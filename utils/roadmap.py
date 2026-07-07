def generate_roadmap(role):

    roadmap = {

        "Data Analyst": [
            "Learn Advanced Excel",
            "Practice SQL",
            "Learn Python",
            "Master Pandas & NumPy",
            "Build Tableau Dashboard",
            "Learn Power BI",
            "Complete 3 Data Analysis Projects",
            "Apply for Internships"
        ],

        "Data Scientist": [
            "Learn Python",
            "Learn Statistics",
            "Master Machine Learning",
            "Learn Deep Learning",
            "Practice Pandas & NumPy",
            "Build ML Projects",
            "Learn Git & GitHub",
            "Apply for Data Science Jobs"
        ],

        "Machine Learning Engineer": [
            "Python",
            "Machine Learning",
            "Deep Learning",
            "TensorFlow",
            "PyTorch",
            "Deployment",
            "AWS Basics",
            "Build ML Portfolio"
        ],

        "Python Developer": [
            "Python Basics",
            "OOP",
            "SQL",
            "Flask",
            "Django",
            "REST APIs",
            "Git & GitHub",
            "Deploy Projects"
        ]

    }

    return roadmap.get(role, [])