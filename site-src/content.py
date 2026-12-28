"""Public website content. Edit these entries, then run python site-src/build.py."""

NAME = "Ghadeer Shaaban"
LINKEDIN = "https://www.linkedin.com/in/ghadeer-shaaban/"
SCHOLAR = "https://scholar.google.com/citations?user=PzQl5swAAAAJ&hl=en"
ORCID = "https://orcid.org/0000-0002-3371-0725"
PROFILES = [
    ("Google Scholar", "https://scholar.google.com/citations?user=PzQl5swAAAAJ&hl=en", "scholar"),
    ("ORCID", ORCID, "orcid"),
    ("HAL", "https://cv.hal.science/ghadeer-shaaban", "hal"),
    ("GitHub", "https://github.com/Ghadeer-SHAABAN", "github"),
    ("LinkedIn", LINKEDIN, "linkedin"),
    ("YouTube", "https://www.youtube.com/@GhadeerShaaban", "youtube"),
]

ABOUT = [
    "I am an R&D Localization Engineer at TLD Robotics. I work on factor graph optimization and Kalman filtering for precise localization.",
    "I hold a PhD in Automatic Control from Université Grenoble Alpes and received the EEATS Doctoral School PhD Prize for my 2025 thesis. My research includes eight articles in journals and conferences in automatic control, a funded research visit to the University of Ottawa (Canada), and a project with Thales on hybrid navigation systems.",
    "At Grenoble INP, I also teach master’s-level lab sessions in control and robotics. During my master’s program at Grenoble INP – Ense³, I ranked first in my class and received the MIAI Excellence Scholarship.",
]

PUBLICATIONS = [
    ("Journal", 2025, "Active Defense Strategy in Cyber-Physical Systems: Misleading Unauthorized Observers", "IEEE Transactions on Control of Network Systems, 12(3), 2404–2415", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.1109/TCNS.2025.3570931"),
    ("Journal", 2025, "Attitude Estimation on SO(3) With Unknown Input", "International Journal of Robust and Nonlinear Control, 35(17), 7355–7366", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.1002/rnc.70060"),
    ("Journal", 2025, "Cyber–physical security of vehicles: Zero dynamics attacks against vehicle's lateral dynamics", "European Journal of Control, 86, 101316", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur, M. Pirani", "10.1016/j.ejcon.2025.101316"),
    ("Journal", 2025, "Position, Velocity, and Attitude Estimation Based on MARG and Position Measurements Under Unknown External Acceleration", "IEEE Control Systems Letters, 9, 1423–1428", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.1109/LCSYS.2025.3579402"),
    ("Journal", 2023, "MARG Sensor-Based Attitude Estimation on SO(3) Under Unknown External Acceleration", "IEEE Control Systems Letters, 7, 3795–3800", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.1109/LCSYS.2023.3342855"),
    ("Conference", 2025, "Secure MARG Sensor-Based Attitude Estimation on SO(3) Under Randomly Occurring False Data Injection Attacks", "European Control Conference (ECC), Thessaloniki, 3101–3106", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.23919/ECC65951.2025.11187231"),
    ("Conference", 2024, "Q-Learning-Based Noise Covariance Matrices Adaptation in Kalman Filter for Inertial Navigation", "IFAC MICNON, IFAC-PapersOnLine, 58(21), 96–101", "G. Shaaban, H. Fourati, C. Prieur, A. Kibangou", "10.1016/j.ifacol.2024.10.150"),
    ("Conference", 2023, "Gyro-Free Kalman Filter with Unknown Inputs for SO(3)-based Attitude Estimation", "IEEE IPIN, Nuremberg, 1–6", "G. Shaaban, H. Fourati, A. Kibangou, C. Prieur", "10.1109/IPIN57070.2023.10332509"),
]

PROJECTS = [
    ("2020", "3-DOF helicopter", "HIAST", "Designed the platform and implemented real-time control and electronic integration in MATLAB/Simulink.", [("Watch demo", "https://youtu.be/x1XhDztmNGM")]),
    ("2020", "Reconfigurable omni-directional robot", "HIAST", "Co-supervised a mobile inspection robot using Mecanum wheels and an arm-mounted camera.", [("Watch demo", "https://youtu.be/15Ht6rU2fsQ"), ("Additional video", "https://youtu.be/AGtaeeuQCqY")]),
    ("2019", "In-pipe inspection robot", "HIAST", "Co-supervised the design and construction of a robot for navigating and inspecting pipes.", [("Watch demo", "https://youtu.be/TRlgrzyw7zg")]),
    ("2018", "Quadcopter control", "HIAST", "Modeled and controlled a quadcopter, implemented the controller on a BeagleBone Blue, and validated it in flight.", [("Preflight test", "https://youtu.be/8W5whFzCcSY"), ("Final preflight test", "https://youtu.be/6KOlls6kV6Q")]),
    ("2017", "3-DOF hover system", "HIAST", "Designed a hover platform, compared control methods, and deployed the controller on an ATmega128.", [("Watch demo", "https://youtu.be/JB5VD4-DIGU")]),
]

EXPERIENCE = [
    ("Sep 2026 – Present", "R&D Localization Engineer", "TLD Robotics", "Toulouse, France", "Develop sensor fusion algorithms in ROS 2 using factor graph optimization and Kalman filtering for precise localization.", "https://www.tld-robotics.com/"),
    ("Oct 2025 – May 2026", "Guidance, Navigation and Control Engineer", "HyLight", "Paris region, France", "Designed flight control and control allocation for a hydrogen-powered airship. Implemented altitude and wind estimators in C++ on PX4 and assessed performance through flight logs and tests.", "https://hylight.aero/"),
    ("Oct 2022 – Sep 2025", "Doctoral Researcher", "GIPSA-lab", "Grenoble, France", "Developed sensor fusion and state estimation methods for position, velocity and attitude under unknown disturbances. Applied Kalman filtering and optimization to navigation and secure estimation.", "https://www.gipsa-lab.grenoble-inp.fr/"),
    ("Jul – Oct 2024", "Visiting PhD Researcher", "University of Ottawa", "Ottawa, Canada", "Studied the security of ground-vehicle lateral dynamics during a 12-week visit funded by the Mitacs Globalink Research Award.", "https://www.uottawa.ca/"),
    ("Feb – Aug 2022", "MSc Research Intern", "GIPSA-lab", "Grenoble, France", "Explored Q-learning for adaptive Kalman filtering and collaborated with Thales on hybrid inertial and visual navigation in the FAUCON-A project.", "https://www.gipsa-lab.grenoble-inp.fr/"),
    ("Jan 2019 – Aug 2021", "Research and Development Engineer", "HIAST", "Damascus, Syria", "Developed and maintained experimental control platforms, integrated electronics, and supported student robotics projects.", "https://hiast.edu.sy/en"),
    ("Jan 2018 – Aug 2021", "Volunteer Coach and Scientific Committee Member", "Distinction and Creativity Agency", "Damascus, Syria", "Trained physics and informatics Olympiad students, prepared and graded national physics tests, and authored informatics contest problems.", ""),
]

TEACHING = [
    ("2022 – 2025", "UGA PhITEM", "67.34 h EqTD", "Robust Control, SISO Feedback Control, State Space Representation, and Perception and State Estimation for Navigation."),
    ("2022 – 2025", "Grenoble INP – Ense³", "57 h EqTD", "Nonlinear and Model Predictive Controls, Artificial Intelligence and Autonomous Systems, and Research Project."),
    ("2019 – 2021", "HIAST", "Undergraduate teaching", "Mobile Robots, Discrete Control, Modeling and Identification, and Engineering Physics. Co-supervised student robotics projects."),
]

EDUCATION = [
    ("2022 – 2025", "PhD in Automatic Control", "Université Grenoble Alpes / GIPSA-lab", "Thesis: Contributions to Navigation Under Unknown Input and Cyber-Physical Security.", "https://theses.fr/2025GRALT037"),
    ("2021 – 2022", "MSc in Mobile, Autonomous and Robotic Systems", "Grenoble INP – Ense³", "Ranked first in the class; MIAI Excellence Scholarship.", ""),
    ("2013 – 2018", "BSc in Electronic Systems Engineering", "Higher Institute for Applied Sciences and Technology", "Ranked first across five academic years.", ""),
]

NEWS = [
    ("Dec 2026", "Award", "EEATS Doctoral School PhD Prize", "Recognized for the 2025 thesis on navigation under unknown input and cyber-physical security."),
    ("Sep 2026", "Career", "Joined TLD Robotics", "Started work as an R&D Localization Engineer in Toulouse, focusing on sensor fusion and precise localization."),
    ("Dec 2025", "Research", "Paper at IEEE CDC", "A joint Control Systems Letters contribution on position, velocity and attitude estimation was presented by the thesis supervisor in Rio de Janeiro."),
    ("Oct 2025", "Career", "Joined HyLight", "Started as a Guidance, Navigation and Control Engineer working on a hydrogen-powered airship."),
    ("Sep 2025", "Milestone", "PhD thesis defended", "Defended the thesis at Université Grenoble Alpes on 12 September 2025."),
    ("Jul 2025", "Community", "International Physics Olympiad volunteer", "Served as team guide for the Slovenian delegation in Paris."),
    ("Jun 2025", "Conference", "European Control Conference", "Presented research on secure attitude estimation and vehicle dynamics security in Thessaloniki. Chaired Sensor and Signal Fusion and co-chaired Fault Tolerant Systems."),
    ("Jul–Oct 2024", "Research", "Research visit to Ottawa", "Completed a Mitacs-funded research visit on the security of ground-vehicle navigation."),
    ("Sep 2024", "Conference", "MICNON in Lyon", "Presented work on Q-learning for adaptive Kalman filtering and inertial navigation."),
    ("Jul 2024", "Conference", "American Control Conference", "Presented work on MARG attitude estimation in Toronto."),
    ("May 2024", "Conference", "SAGIP Annual Congress", "Presented attitude estimation with unknown input at INSA Lyon."),
    ("Aug 2023", "Training", "International Summer School of Automatic Control", "Attended the 44th edition in Grenoble."),
    ("Jun 2023", "Training", "EECI International Graduate School on Control", "Attended the M19 course on nonlinear observer design in Cagliari."),
    ("2023", "Research", "Conference and doctoral presentations", "Presented attitude estimation work at IPIN and SYNOBS, and posters at the EEATS Doctoral Day and GIPSA-lab Laboratory Day."),
    ("Oct 2022", "Milestone", "Started doctoral research", "Began the PhD in Automatic Control at Université Grenoble Alpes and GIPSA-lab."),
    ("Jun 2022", "Milestone", "Master’s thesis defense", "Defended the MARS master’s thesis at Grenoble INP – Ense³."),
    ("Feb 2022", "Research", "Master’s research internship", "Started work at GIPSA-lab on adaptive Kalman filtering and hybrid navigation with Thales."),
    ("Sep 2021", "Milestone", "Started the MARS master’s program", "Joined Grenoble INP – Ense³ to study mobile, autonomous and robotic systems."),
    ("2021", "Community", "National examination preparation", "One of three contributors to the final physics examination for the second session of the Syrian national baccalaureate."),
    ("Apr 2021", "Outreach", "Map of Control Theory in Arabic", "Co-translated Brian Douglas’s Map of Control Theory into Arabic."),
    ("2019", "Community", "National C++ training camp", "Led the organization of a four-week problem-solving camp for more than 100 students from Syrian universities."),
]

CERTIFICATES = [
    ("Dec 2026", "EEATS Doctoral School PhD Prize", "Université Grenoble Alpes", "eeats-prize.jpg", "eeats-prize.jpg"),
    ("14 Jul 2019", "ICPC Contest Judge", "Damascus University Collegiate Programming Contest", "staff-judge.png", "staff-judge.jpg"),
    ("10 Jul 2019", "ICPC Chief Judge", "Aleppo University Contest", "staff-chief-judge.png", "staff-chief-judge.jpg"),
    ("2016", "First Place, HIAST CPC", "Damascus, Syria · Team Tornado", "hiast-2016.jpeg", "hiast-2016.jpg"),
    ("2013", "IPhO Honorable Mention", "44th International Physics Olympiad, Copenhagen", "ipho-2013.pdf", "ipho-2013.jpg"),
    ("2012", "IPhO Honorable Mention", "43rd International Physics Olympiad, Estonia", "ipho-2012.pdf", "ipho-2012.jpg"),
]

ACADEMIC_RECORDS = [
    ("2026", "EEATS Doctoral School PhD Prize", "Université Grenoble Alpes", "Awarded for the quality, originality and scientific impact of the doctoral research defended in 2025."),
    ("2021–2022", "MSc in Mobile, Autonomous and Robotic Systems", "Grenoble INP – Ense³", "Graduated first out of 16 students with 16.84/20 and the Très Bien distinction. Received the MIAI Excellence Scholarship."),
    ("2013–2018", "BSc in Electronic Systems Engineering", "HIAST, Damascus", "Graduated with 92.03% and the Excellent distinction. Ranked first in every academic year."),
]

GRANTS = [
    ("2024", "Mitacs Globalink Research Award", "CAD 6,000 for a 12-week research visit to the University of Ottawa.", "https://www.mitacs.ca/our-programs/globalink-research-award/"),
    ("2023", "EECI International Graduate School on Control Grant", "EUR 400 in support of the M19 nonlinear observer design course in Cagliari.", "https://www.eeci-igsc.eu/"),
    ("2021–2022", "MIAI Excellence Scholarship", "EUR 8,000 for the M2 year of the MARS master’s program.", "https://miai.univ-grenoble-alpes.fr/"),
]

COMPETITIONS = [
    ("World Robot Olympiad", "Coached Team FLYBACK to first place in the 2019 Syrian national Advanced Robotics Challenge. The team built an omni-directional robot for mapping and navigation.", [("World Robot Olympiad", "https://wro-association.org/"), ("Robot demo", "https://youtu.be/X9q0CHJmqxc")]),
    ("ICPC – International Collegiate Programming Contest", "Won the HIAST university contest in 2016 and placed third among officially ranked teams in the 2017 Syrian national contest. Qualified for the Africa and Arab Collegiate Programming Championship in 2016, 2017 and 2018. Served as judge in Damascus and chief judge in Aleppo in 2019.", [("ICPC profile", "https://icpc.global/ICPCID/VOZEMJOHNMDG")]),
    ("IPhO – International Physics Olympiad", "After winning the Syrian National Physics Olympiad, represented Syria at IPhO in Bangkok in 2011, Tallinn and Tartu in 2012, and Copenhagen in 2013. Received honorable mentions in 2012 and 2013.", [("International Physics Olympiad", "https://www.ipho-new.org/")]),
]
