# Projects data structure for easy content management
PROJECTS_DATA = [
    {
        'id': 'mobile-apps',
        'title': 'Mobile Apps',
        'is_open': False,
        'content': {
            # 'image': '/static/core/media/mobile-apps-preview.jpg',
            'projects': [
                {
                    'title': 'Loading...',
                    'description': 'Fusce ac malesuada risus, eget egestas nunc. In non est massa. Mauris id diam quis mauris convallis ultricies. Morbi sit amet tempus arcu, in pretium lectus. Cras eleifend nisi in nisl scelerisque sollicitudin. Aenean arcu velit, varius id ligula sit amet, ornare porta quam. Aenean consequat hendrerit dolor ut dapibus.',
                    'download_links': [
                        {
                            'type': 'app-store',
                            'url': '#',
                            'image': '/static/core/media/Download_on_the_App_Store_Badge_US-UK_RGB_blk_092917.svg',
                            'alt': 'Download on App Store'
                        },
                        {
                            'type': 'google-play',
                            'url': '#',
                            'image': '/static/core/media/GetItOnGooglePlay_Badge_Web_color_English.png',
                            'alt': 'Get it on Google Play'
                        }
                    ]
                },
                # {
                #     'title': 'CBP Home',
                #     'description': 'CBP Home is a mobile application that grants you access to a variety of services provided by U.S. Customs and Border Protection (CBP). Through a series of guided questions, the app directs you to the appropriate services based on your needs. The CBP Home mobile application is FREE to use and available to everyone who has access to a mobile device. You can download the app from the Apple App and Google Play stores.',
                #     'download_links': [
                #         {
                #             'type': 'app-store',
                #             'url': '#',
                #             'image': '/static/core/media/app-store-badge.png',
                #             'alt': 'Download on App Store'
                #         },
                #         {
                #             'type': 'google-play',
                #             'url': '#',
                #             'image': '/static/core/media/google-play-badge.png',
                #             'alt': 'Get it on Google Play'
                #         }
                #     ]
                # },
                # {
                #     'title': 'Civics Test Study Tools',
                #     'description': 'The USCIS: Civics Test Study Tools helps you prepare for the civics test during the naturalization interview. It also has a game to challenge your civics knowledge, reminder notifications, and review of past tests. You can download the app for free from Apple\'s App Store and Google Play.'
                # }
            ]
        }
    },
    {
        'id': 'web-apps',
        'title': 'Web Apps',
        'is_open': False,
        'content': {
            'projects': [
                {
                    'title': 'Personal Portfolio Website',
                    'description': 'A modern, responsive personal website built with Django and featuring a clean, minimalist design. The site includes a blog system, project showcase, podcast integration, and music section. Built with performance in mind using modern web technologies.',
                    'tech_stack': ['Django', 'HTML5', 'CSS3', 'JavaScript', 'PostgreSQL']
                },
                # {
                #     'title': 'Blog Management System',
                #     'description': 'A comprehensive content management system for personal blogging with features including article categorization, image management, SEO optimization, and responsive design. Supports markdown editing and automatic image optimization.',
                #     'tech_stack': ['Python', 'Django', 'SQLite', 'Bootstrap']
                # }
            ]
        }
    },
    {
        'id': 'data-science',
        'title': 'Data Science & Analytics',
        'is_open': False,
        'content': {
            'projects': [
                {
                    'title': 'Movie Recommender System',
                    'description': 'A predictive model built using the MovieLens dataset to generate personalized movie recommendations. Implemented collaborative filtering techniques and evaluated performance across multiple accuracy metrics.',
                    'tech_stack': ['R', 'tidyverse', 'caret', 'ggplot2'],
                    'links': [
                        {
                            'text': 'View Report',
                            'url': 'https://github.com/LeroySBN/recommender_system/blob/main/report.pdf',
                            'external': True
                        },
                    ]
                },
                {
                    'title': 'Sales Performance Dashboard',
                    'description': 'An interactive Tableau dashboard created from large sales datasets to track revenue trends, product performance, and regional insights. Included data cleaning, transformation, and visual storytelling for stakeholder decision-making.',
                    # 'tech_stack': ['Tableau', 'SQL', 'Excel', 'Pandas'],
                    'links': [
                        {
                            'text': 'View Dashboard',
                            'url': 'https://public.tableau.com/views/TableauFundamentals_16648681774780/SalesDashboard?:language=en-GB&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link',
                            'external': True
                        },
                    ]
                },
            ]
        }
    },
    {
        'id': 'open-source',
        'title': 'Open Source Contributions',
        'is_open': False,
        'content': {
            'projects': [
                # {
                #     'title': 'Django Community Projects',
                #     'description': 'Active contributor to various Django packages and community projects. Contributions include bug fixes, feature enhancements, and documentation improvements across multiple repositories.',
                #     'links': [
                #         {
                #             'text': 'View GitHub Profile',
                #             'url': 'https://github.com',
                #             'external': True
                #         },
                #         {
                #             'text': 'Django Packages',
                #             'url': '#',
                #             'external': True
                #         }
                #     ]
                # },
                {
                    'title': 'Music Technology Tools',
                    'description': 'Development of open-source tools for DJs and music producers, including beat matching algorithms, playlist optimization tools, and audio analysis libraries.',
                    'tech_stack': ['Python', 'NumPy', 'Librosa', 'PyAudio']
                }
            ]
        }
    }
]
