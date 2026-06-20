import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from jobs.models import Category, Company, Job


class Command(BaseCommand):
    help = 'Seed the database with dummy job data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding database...')

        # ── Categories ──
        categories_data = [
            ('Software Development', 'code', 'software-development'),
            ('Data Science & AI', 'brain', 'data-science-ai'),
            ('DevOps & Cloud', 'server', 'devops-cloud'),
            ('UI/UX Design', 'palette', 'ui-ux-design'),
            ('Cybersecurity', 'shield-alt', 'cybersecurity'),
            ('Product Management', 'tasks', 'product-management'),
            ('Mobile Development', 'mobile-alt', 'mobile-development'),
            ('Quality Assurance', 'bug', 'quality-assurance'),
        ]
        categories = {}
        for name, icon, slug in categories_data:
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon})
            categories[slug] = cat
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(categories)} categories'))

        # ── Companies ──
        companies_data = [
            {'name': 'TechNova Solutions', 'location': 'Bangalore, India', 'industry': 'Information Technology', 'size': '201-500', 'website': 'https://technova.example.com', 'description': 'TechNova Solutions is a leading software services company specializing in cloud-native applications, microservices, and enterprise SaaS platforms. We work with Fortune 500 clients across the globe.', 'founded_year': 2015},
            {'name': 'Google', 'location': 'Mountain View, CA, USA', 'industry': 'Technology', 'size': '500+', 'website': 'https://google.com', 'description': 'Google is a multinational technology company specializing in Internet-related services and products, including search, cloud computing, software, and hardware.', 'founded_year': 1998},
            {'name': 'Infosys', 'location': 'Pune, India', 'industry': 'IT Consulting', 'size': '500+', 'website': 'https://infosys.com', 'description': 'Infosys is a global leader in next-generation digital services and consulting. We enable clients in 56 countries to navigate their digital transformation.', 'founded_year': 1981},
            {'name': 'Stripe', 'location': 'San Francisco, CA, USA', 'industry': 'FinTech', 'size': '201-500', 'website': 'https://stripe.com', 'description': 'Stripe is a technology company that builds economic infrastructure for the internet. Businesses of every size use our software to accept payments and manage online transactions.', 'founded_year': 2010},
            {'name': 'Flipkart', 'location': 'Bangalore, India', 'industry': 'E-Commerce', 'size': '500+', 'website': 'https://flipkart.com', 'description': 'Flipkart is India\'s leading e-commerce marketplace offering over 150 million products across 80+ categories including electronics, fashion, and groceries.', 'founded_year': 2007},
            {'name': 'Shopify', 'location': 'Ottawa, Canada', 'industry': 'E-Commerce / SaaS', 'size': '500+', 'website': 'https://shopify.com', 'description': 'Shopify is a commerce platform that allows anyone to set up an online store and sell their products. We power over 1.7 million businesses worldwide.', 'founded_year': 2006},
            {'name': 'Razorpay', 'location': 'Bangalore, India', 'industry': 'FinTech', 'size': '51-200', 'website': 'https://razorpay.com', 'description': 'Razorpay is India\'s leading full-stack financial solutions company, offering payment gateway, business banking, and lending solutions to businesses.', 'founded_year': 2014},
            {'name': 'Microsoft', 'location': 'Hyderabad, India', 'industry': 'Technology', 'size': '500+', 'website': 'https://microsoft.com', 'description': 'Microsoft develops and supports software, services, devices, and solutions worldwide. Our mission is to empower every person and organization on the planet.', 'founded_year': 1975},
            {'name': 'Atlassian', 'location': 'Sydney, Australia', 'industry': 'Software / SaaS', 'size': '500+', 'website': 'https://atlassian.com', 'description': 'Atlassian builds software products like Jira, Confluence, and Trello that help teams organize, discuss, and complete shared work.', 'founded_year': 2002},
            {'name': 'Zerodha', 'location': 'Bangalore, India', 'industry': 'FinTech', 'size': '51-200', 'website': 'https://zerodha.com', 'description': 'Zerodha is India\'s largest stock broker offering flat fee brokerage. We have pioneered discount broking and FinTech innovation in India.', 'founded_year': 2010},
        ]
        companies = []
        for data in companies_data:
            company, _ = Company.objects.get_or_create(name=data['name'], defaults=data)
            companies.append(company)
        self.stdout.write(self.style.SUCCESS(f'  ✓ {len(companies)} companies'))

        # ── Jobs ──
        jobs_data = [
            # ── Software Development ──
            {'title': 'Senior Python Developer', 'company': 'TechNova Solutions', 'category': 'software-development', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 2000000, 'salary_max': 3500000, 'salary_currency': 'INR', 'skills_required': 'Python, Django, REST APIs, PostgreSQL, Redis, Docker', 'is_featured': True,
             'description': 'We are looking for an experienced Senior Python Developer to join our backend engineering team. You will be responsible for designing and building high-performance, scalable web applications using Django and Python.\n\nYou will work with a talented team of engineers building products that serve millions of users. This is a hands-on role with significant impact on the entire tech stack.',
             'requirements': '• 5+ years of experience with Python\n• Strong experience with Django/Flask\n• Expert-level SQL and database design\n• Experience with message queues (RabbitMQ, Celery)\n• Familiarity with CI/CD pipelines\n• Strong problem-solving skills',
             'responsibilities': '• Design and implement RESTful APIs\n• Optimize database queries for performance\n• Mentor junior engineers\n• Conduct code reviews\n• Collaborate with product and design teams',
             'benefits': '• Competitive salary with annual bonus\n• Health insurance for family\n• Flexible work hours\n• Learning and development budget\n• Stock options'},

            {'title': 'Full Stack Engineer (React + Node.js)', 'company': 'Stripe', 'category': 'software-development', 'location_type': 'international', 'location': 'San Francisco', 'country': 'USA', 'job_type': 'full_time', 'experience_level': 'mid', 'salary_min': 150000, 'salary_max': 220000, 'salary_currency': 'USD', 'skills_required': 'React, Node.js, TypeScript, GraphQL, AWS, PostgreSQL', 'is_featured': True,
             'description': 'Join Stripe\'s engineering team to build the financial infrastructure that powers the internet economy. You will work on full-stack features that millions of businesses rely on daily.',
             'requirements': '• 3-5 years of full-stack development experience\n• Proficiency in React and Node.js\n• Experience with TypeScript\n• Understanding of financial systems is a plus\n• Strong CS fundamentals',
             'responsibilities': '• Build and maintain full-stack features\n• Improve API reliability and performance\n• Work closely with product managers and designers\n• Ship code to production multiple times a day',
             'benefits': '• Top-of-market compensation\n• Equity package\n• Remote-friendly\n• Annual learning stipend of $5,000\n• Wellness allowance'},

            {'title': 'Backend Developer (Java / Spring Boot)', 'company': 'Infosys', 'category': 'software-development', 'location_type': 'domestic', 'location': 'Pune', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'mid', 'salary_min': 1200000, 'salary_max': 2000000, 'salary_currency': 'INR', 'skills_required': 'Java, Spring Boot, Hibernate, MySQL, Kafka, Microservices',
             'description': 'We are hiring a Backend Developer to work on large-scale enterprise applications. You will develop microservices handling millions of transactions.',
             'requirements': '• 3+ years of Java experience\n• Experience with Spring Boot and Hibernate\n• Understanding of microservices architecture\n• Knowledge of messaging systems like Kafka',
             'responsibilities': '• Develop and maintain backend microservices\n• Write unit and integration tests\n• Participate in system design discussions\n• Deploy services on cloud infrastructure',
             'benefits': '• Health and dental insurance\n• Annual bonus\n• Training programs\n• Cafeteria and gym'},

            {'title': 'Junior Frontend Developer', 'company': 'Flipkart', 'category': 'software-development', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'junior', 'salary_min': 800000, 'salary_max': 1400000, 'salary_currency': 'INR', 'skills_required': 'React, JavaScript, HTML, CSS, Redux, Webpack',
             'description': 'Join Flipkart\'s consumer web team and build delightful shopping experiences for millions of users. Great opportunity for a junior developer to grow fast.',
             'requirements': '• 1-2 years of frontend development experience\n• Proficiency in React and JavaScript\n• Understanding of responsive design\n• Basic knowledge of web performance optimization',
             'responsibilities': '• Build interactive UI components\n• Optimize page load times\n• Collaborate with UX designers\n• Fix bugs and improve user experience',
             'benefits': '• Competitive salary\n• Employee discount on Flipkart\n• Health insurance\n• Learning opportunities'},

            # ── Data Science & AI ──
            {'title': 'Machine Learning Engineer', 'company': 'Google', 'category': 'data-science-ai', 'location_type': 'international', 'location': 'Mountain View, CA', 'country': 'USA', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 180000, 'salary_max': 280000, 'salary_currency': 'USD', 'skills_required': 'Python, TensorFlow, PyTorch, MLOps, Kubernetes, BigQuery', 'is_featured': True,
             'description': 'Work on cutting-edge ML models powering Google Search, Assistant, and Cloud AI. You\'ll design, train, and deploy machine learning systems at unprecedented scale.',
             'requirements': '• 5+ years of ML engineering experience\n• PhD or MS in CS, ML, or related field preferred\n• Expert in TensorFlow or PyTorch\n• Experience with large-scale distributed training\n• Published research is a plus',
             'responsibilities': '• Design and train production ML models\n• Improve model accuracy and latency\n• Build ML pipelines and infrastructure\n• Collaborate with research scientists',
             'benefits': '• Industry-leading compensation\n• RSUs and bonuses\n• On-campus amenities\n• 20% time for personal projects'},

            {'title': 'Data Analyst', 'company': 'Razorpay', 'category': 'data-science-ai', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'junior', 'salary_min': 900000, 'salary_max': 1500000, 'salary_currency': 'INR', 'skills_required': 'Python, SQL, Tableau, Excel, Statistics, Pandas',
             'description': 'We\'re looking for a Data Analyst to help us make data-driven decisions. You\'ll work closely with product, marketing, and business teams to uncover insights from payment data.',
             'requirements': '• 1-2 years of data analysis experience\n• Strong SQL skills\n• Experience with visualization tools (Tableau/PowerBI)\n• Understanding of basic statistics',
             'responsibilities': '• Build dashboards and reports\n• Perform ad-hoc analysis\n• Identify trends and anomalies\n• Present findings to stakeholders',
             'benefits': '• Startup culture\n• ESOP options\n• Health insurance\n• Team outings'},

            {'title': 'AI Research Scientist', 'company': 'Microsoft', 'category': 'data-science-ai', 'location_type': 'domestic', 'location': 'Hyderabad', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 3000000, 'salary_max': 5000000, 'salary_currency': 'INR', 'skills_required': 'Python, Deep Learning, NLP, Computer Vision, Azure ML, Research',
             'description': 'Join Microsoft Research India to push the boundaries of AI. Work on problems in NLP, computer vision, and responsible AI with world-class researchers.',
             'requirements': '• PhD in ML, NLP, or Computer Vision\n• 3+ publications in top-tier venues (NeurIPS, ICML, ACL)\n• Strong coding skills in Python\n• Experience with large language models',
             'responsibilities': '• Conduct original research\n• Publish at top conferences\n• Prototype and transfer research to products\n• Mentor interns and junior researchers',
             'benefits': '• World-class research environment\n• Competitive compensation\n• Conference travel budget\n• Flexible hours'},

            # ── DevOps & Cloud ──
            {'title': 'Senior DevOps Engineer', 'company': 'Shopify', 'category': 'devops-cloud', 'location_type': 'remote', 'location': 'Remote', 'country': 'Anywhere', 'job_type': 'remote', 'experience_level': 'senior', 'salary_min': 140000, 'salary_max': 200000, 'salary_currency': 'USD', 'skills_required': 'AWS, Kubernetes, Terraform, Docker, CI/CD, Linux, Prometheus', 'is_featured': True,
             'description': 'Help us scale the infrastructure that powers 1.7 million merchants globally. You\'ll design and operate cloud infrastructure handling Black Friday-level traffic every day.',
             'requirements': '• 5+ years of DevOps/SRE experience\n• Deep expertise with AWS or GCP\n• Expert in Kubernetes and container orchestration\n• Strong scripting skills (Bash, Python)\n• Experience with infrastructure-as-code',
             'responsibilities': '• Design and maintain cloud infrastructure\n• Build and improve CI/CD pipelines\n• Automate operational tasks\n• Respond to and learn from incidents\n• Set SLOs and monitor system health',
             'benefits': '• Fully remote with flexible hours\n• Home office stipend\n• Stock options\n• Generous PTO\n• Health benefits'},

            {'title': 'Cloud Architect (Azure)', 'company': 'Infosys', 'category': 'devops-cloud', 'location_type': 'domestic', 'location': 'Hyderabad', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'lead', 'salary_min': 2500000, 'salary_max': 4000000, 'salary_currency': 'INR', 'skills_required': 'Azure, ARM Templates, Azure DevOps, Terraform, Networking, Security',
             'description': 'Lead cloud migration and architecture projects for global enterprise clients. Design solutions on Microsoft Azure that are secure, scalable, and cost-effective.',
             'requirements': '• 8+ years of IT experience with 4+ in cloud\n• Azure Solutions Architect certification\n• Experience with hybrid cloud architectures\n• Strong understanding of networking and security',
             'responsibilities': '• Design cloud architectures for enterprise clients\n• Lead cloud migration projects\n• Create technical documentation\n• Mentor engineering teams',
             'benefits': '• Leadership role\n• Global travel opportunities\n• Certification reimbursement\n• Performance bonuses'},

            # ── UI/UX Design ──
            {'title': 'Senior UX Designer', 'company': 'Atlassian', 'category': 'ui-ux-design', 'location_type': 'international', 'location': 'Sydney', 'country': 'Australia', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 120000, 'salary_max': 170000, 'salary_currency': 'AUD', 'skills_required': 'Figma, User Research, Prototyping, Design Systems, Accessibility',
             'description': 'Design experiences that help millions of teams collaborate better. You\'ll shape the future of products like Jira and Confluence.',
             'requirements': '• 5+ years of UX design experience\n• Strong portfolio showing end-to-end design process\n• Experience with design systems\n• Understanding of accessibility standards',
             'responsibilities': '• Lead design for key product areas\n• Conduct user research and usability testing\n• Create wireframes, prototypes, and specs\n• Collaborate with engineers and PMs',
             'benefits': '• Relocation support\n• Generous equity\n• Learning budget\n• Flexible work arrangements'},

            {'title': 'UI Designer (Mobile)', 'company': 'Flipkart', 'category': 'ui-ux-design', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'mid', 'salary_min': 1500000, 'salary_max': 2500000, 'salary_currency': 'INR', 'skills_required': 'Figma, Sketch, Mobile Design, iOS, Android, Animation',
             'description': 'Design beautiful, intuitive mobile shopping experiences for India\'s largest e-commerce app used by 200M+ users.',
             'requirements': '• 3+ years of mobile UI design experience\n• Strong visual design skills\n• Understanding of iOS and Android design guidelines\n• Experience with motion design',
             'responsibilities': '• Design mobile app screens and flows\n• Create design specifications for developers\n• Maintain and evolve the mobile design system\n• Conduct A/B tests on design variations',
             'benefits': '• Creative work environment\n• Annual design conference budget\n• Health & wellness benefits\n• Employee discounts'},

            # ── Cybersecurity ──
            {'title': 'Security Engineer', 'company': 'Razorpay', 'category': 'cybersecurity', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'mid', 'salary_min': 1800000, 'salary_max': 3000000, 'salary_currency': 'INR', 'skills_required': 'Application Security, OWASP, Penetration Testing, Python, AWS Security',
             'description': 'Protect financial infrastructure processing billions in payments. You\'ll identify vulnerabilities and build security tooling for our platform.',
             'requirements': '• 3+ years in application security\n• OWASP Top 10 expertise\n• Experience with penetration testing tools\n• Knowledge of PCI-DSS compliance\n• Scripting skills in Python',
             'responsibilities': '• Conduct security assessments and pen testing\n• Build automated security scanning tools\n• Review code for security vulnerabilities\n• Define security policies and best practices',
             'benefits': '• High-impact security role\n• Bug bounty bonus program\n• Conference sponsorship\n• ESOPs'},

            # ── Product Management ──
            {'title': 'Senior Product Manager', 'company': 'Zerodha', 'category': 'product-management', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 2500000, 'salary_max': 4000000, 'salary_currency': 'INR', 'skills_required': 'Product Strategy, Analytics, SQL, A/B Testing, FinTech, User Research',
             'description': 'Own the product roadmap for India\'s largest stock brokerage platform. Shape how millions of Indians invest and trade in the capital markets.',
             'requirements': '• 5+ years of product management experience\n• Strong analytical and data skills\n• Understanding of capital markets is a big plus\n• Experience with B2C products at scale',
             'responsibilities': '• Define product vision and roadmap\n• Prioritize features based on user research and data\n• Work with engineering, design, and compliance teams\n• Measure and iterate on product metrics',
             'benefits': '• High ownership and impact\n• Profit-sharing bonus\n• Health insurance\n• Annual retreat'},

            {'title': 'Associate Product Manager', 'company': 'Google', 'category': 'product-management', 'location_type': 'international', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'entry', 'salary_min': 2000000, 'salary_max': 3200000, 'salary_currency': 'INR', 'skills_required': 'Product Thinking, Data Analysis, Communication, SQL, Prototyping',
             'description': 'Google\'s APM program is one of the most prestigious rotational PM programs in tech. Work on products used by billions of people worldwide.',
             'requirements': '• Recent graduate (BS/MS) in any field\n• Strong problem-solving skills\n• Excellent communication abilities\n• Technical aptitude\n• Passion for technology products',
             'responsibilities': '• Define feature requirements\n• Analyze user data and metrics\n• Coordinate cross-functional teams\n• Launch features to millions of users',
             'benefits': '• World-class mentorship\n• Rotation across teams\n• Google perks and benefits\n• Fast career growth'},

            # ── Mobile Development ──
            {'title': 'iOS Developer (Swift)', 'company': 'Shopify', 'category': 'mobile-development', 'location_type': 'remote', 'location': 'Remote', 'country': 'Anywhere', 'job_type': 'remote', 'experience_level': 'mid', 'salary_min': 120000, 'salary_max': 175000, 'salary_currency': 'USD', 'skills_required': 'Swift, SwiftUI, UIKit, Core Data, REST APIs, Git',
             'description': 'Build the Shopify mobile app used by merchants worldwide to manage their businesses on-the-go. Work fully remote with a world-class mobile team.',
             'requirements': '• 3+ years of iOS development experience\n• Proficiency in Swift and SwiftUI\n• Published apps on the App Store\n• Understanding of mobile architecture patterns',
             'responsibilities': '• Build new features for the Shopify iOS app\n• Improve app performance and reliability\n• Write comprehensive tests\n• Participate in design and architecture reviews',
             'benefits': '• Fully remote\n• Home office budget\n• Stock options\n• Annual summit travel'},

            {'title': 'React Native Developer', 'company': 'Flipkart', 'category': 'mobile-development', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'mid', 'salary_min': 1400000, 'salary_max': 2200000, 'salary_currency': 'INR', 'skills_required': 'React Native, JavaScript, TypeScript, Redux, Native Modules',
             'description': 'Build cross-platform mobile features for one of India\'s most-used apps. Work with a hybrid team using both native and React Native.',
             'requirements': '• 2-4 years of React Native experience\n• Experience with native modules (iOS/Android)\n• Understanding of mobile app lifecycle\n• Performance optimization experience',
             'responsibilities': '• Develop cross-platform mobile features\n• Bridge native functionality with React Native\n• Optimize for performance and battery life\n• Collaborate with native iOS and Android teams',
             'benefits': '• Fast-paced environment\n• Technical growth opportunities\n• Employee discounts\n• Health benefits'},

            # ── Quality Assurance ──
            {'title': 'Senior QA Engineer (Automation)', 'company': 'Microsoft', 'category': 'quality-assurance', 'location_type': 'domestic', 'location': 'Hyderabad', 'country': 'India', 'job_type': 'full_time', 'experience_level': 'senior', 'salary_min': 2000000, 'salary_max': 3500000, 'salary_currency': 'INR', 'skills_required': 'Selenium, Python, Java, CI/CD, API Testing, Performance Testing', 'is_featured': True,
             'description': 'Join Microsoft\'s quality engineering team to ensure world-class quality for Azure cloud services used by millions of enterprises globally.',
             'requirements': '• 5+ years in test automation\n• Expert in Selenium/Playwright\n• Strong programming in Python or Java\n• Experience with performance testing tools\n• Understanding of cloud services',
             'responsibilities': '• Design and implement test automation frameworks\n• Build CI/CD test pipelines\n• Conduct performance and load testing\n• Define quality metrics and standards\n• Mentor junior QA engineers',
             'benefits': '• Microsoft employee benefits\n• Health insurance for family\n• Annual bonuses\n• Learning and certification budget\n• Flexible work policy'},

            # ── More diverse jobs ──
            {'title': 'Freelance WordPress Developer', 'company': 'TechNova Solutions', 'category': 'software-development', 'location_type': 'remote', 'location': 'Remote', 'country': 'Anywhere', 'job_type': 'freelance', 'experience_level': 'mid', 'salary_min': 50000, 'salary_max': 100000, 'salary_currency': 'INR', 'skills_required': 'WordPress, PHP, MySQL, CSS, JavaScript, WooCommerce',
             'description': 'We need a freelance WordPress developer for a 3-month project building custom e-commerce solutions for our clients.',
             'requirements': '• 3+ years of WordPress development\n• Experience with WooCommerce\n• Custom theme and plugin development\n• Good communication skills',
             'responsibilities': '• Build custom WordPress themes\n• Develop plugins as needed\n• Optimize site performance\n• Provide documentation',
             'benefits': '• Flexible schedule\n• Work from anywhere\n• Potential for long-term engagement'},

            {'title': 'Data Engineering Intern', 'company': 'Zerodha', 'category': 'data-science-ai', 'location_type': 'domestic', 'location': 'Bangalore', 'country': 'India', 'job_type': 'internship', 'experience_level': 'entry', 'salary_min': 25000, 'salary_max': 50000, 'salary_currency': 'INR', 'skills_required': 'Python, SQL, ETL, Apache Spark, Data Pipelines',
             'description': 'Join our data engineering team as an intern and work on real data pipelines processing millions of stock market transactions daily.',
             'requirements': '• Currently pursuing or recently completed B.Tech/M.Tech/MS\n• Strong fundamentals in Python and SQL\n• Interest in data engineering and FinTech\n• Basic understanding of distributed systems',
             'responsibilities': '• Build and maintain ETL pipelines\n• Write data quality checks\n• Assist in data warehouse design\n• Document data flows',
             'benefits': '• Stipend + PPO opportunity\n• Mentorship from senior engineers\n• Real-world FinTech experience\n• Certificate of completion'},

            {'title': 'Part-Time Technical Writer', 'company': 'Atlassian', 'category': 'product-management', 'location_type': 'remote', 'location': 'Remote', 'country': 'Anywhere', 'job_type': 'part_time', 'experience_level': 'mid', 'salary_min': 40000, 'salary_max': 70000, 'salary_currency': 'USD', 'skills_required': 'Technical Writing, Markdown, Git, API Documentation, Developer Experience',
             'description': 'Write clear, comprehensive documentation for Atlassian\'s developer platform. Part-time role perfect for experienced tech writers.',
             'requirements': '• 3+ years of technical writing experience\n• Experience documenting APIs and SDKs\n• Familiarity with developer tools and workflows\n• Excellent English writing skills',
             'responsibilities': '• Write and maintain API documentation\n• Create developer guides and tutorials\n• Review and edit existing documentation\n• Collaborate with engineering teams',
             'benefits': '• Flexible part-time hours\n• Fully remote\n• Atlassian product access\n• Competitive hourly rate'},

            {'title': 'Contract DevSecOps Engineer', 'company': 'Stripe', 'category': 'cybersecurity', 'location_type': 'international', 'location': 'London', 'country': 'UK', 'job_type': 'contract', 'experience_level': 'senior', 'salary_min': 600, 'salary_max': 800, 'salary_currency': 'GBP', 'skills_required': 'DevSecOps, AWS, SAST/DAST, Terraform, Compliance, Python',
             'description': '6-month contract to help integrate security into our CI/CD pipelines and ensure compliance with UK/EU financial regulations.',
             'requirements': '• 5+ years in DevSecOps or security engineering\n• Experience with SAST/DAST tools\n• Knowledge of PCI-DSS and GDPR\n• Strong AWS security expertise',
             'responsibilities': '• Integrate security scanning into CI/CD\n• Build compliance automation tools\n• Conduct security audits\n• Create security runbooks',
             'benefits': '• Competitive daily rate\n• Central London office\n• Work with world-class engineering team\n• Potential for extension'},
        ]

        company_map = {c.name: c for c in companies}
        now = timezone.now()
        created = 0

        for i, data in enumerate(jobs_data):
            company_name = data.pop('company')
            cat_slug = data.pop('category')
            company = company_map[company_name]
            category = categories[cat_slug]

            # Stagger creation dates
            data['created_at'] = now - timedelta(days=random.randint(1, 30))
            data['deadline'] = now + timedelta(days=random.randint(14, 90))

            if not Job.objects.filter(title=data['title'], company=company).exists():
                Job.objects.create(company=company, category=category, **data)
                created += 1

        self.stdout.write(self.style.SUCCESS(f'  ✓ {created} jobs created'))
        self.stdout.write(self.style.SUCCESS('✅ Database seeded successfully!'))
