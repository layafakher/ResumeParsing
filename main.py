# from PyPDF2 import PdfReader, PdfFileWriter, PdfFileMerger
# import os
import pandas as pd
import numpy as np
import re
from nltk.corpus import stopwords
import re
from os.path import join
import nltk
from nltk import ne_chunk, pos_tag, word_tokenize
from nltk.tree import Tree
import spacy

nltk.download('stopwords')
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')
import spacy
import en_core_web_sm
from spacy.matcher import Matcher
import pandas as pd
import spacy
from nltk import ne_chunk, pos_tag, word_tokenize
from nltk.tree import Tree

nlp = spacy.load('en_core_web_sm')
from collections import defaultdict  # Library for default dictionaries
from nltk.corpus import stopwords  # Library for stopwords
from nltk.tokenize import word_tokenize  # Functions for tokenizing sentences
from textblob import TextBlob

with open('interests.json', 'r') as f:
    text = f.read()
print(text)

text = text.replace("[", "")
text = text.replace("]", "")
text = text.replace("'", "")
text = text.replace("\"", "")

all_interests = text.split(", ")
all_interests = [word.lower() for word in all_interests]
all_interests = list(set(all_interests))

keywords1 = ['Generative AI', 'Large Language Models', 'Computer Vision', 'reinforcement learning', 'deep learning']
keywords1 = [word.lower() for word in keywords1]
keywords = []
for key in keywords1:
    if key in all_interests:
        keywords.append(key)
print("**************************************************")
print(keywords)

# keywords = ['generative ai', 'large language models', 'computer vision', 'reinforcement learning', 'deep learning']
from sentence_transformers import SentenceTransformer, util

preprocessed_keywords = [keyword.lower() for keyword in keywords]

# model = SentenceTransformer('sentence-transformers/all-roberta-large-v1')
model = SentenceTransformer('./all-roberta-large-v1')

embeddings_keywords = [model.encode(keyword, convert_to_tensor=True) for keyword in preprocessed_keywords]

documents = [
    "Tanaz Ghahremani - CV 1 Tanaz  Ghahremani  Computer Engineer EDUCATION  2019  – 2023 : Bachelor’s in Computer Engineering,  K. N. Toosi University  of Technology, Tehran, Iran. Thesis Title : EV Charging/Discharging Scheduling Based on Reinforcement Learning  (score : 20/20) Cumulative GPA : 3.89/4 (18.40 /20.0 ) INTERESTS  General   Machine Learning, Deep Learning, Reinforcement Learning, Computer Vision, Computati onal Biology and  Bioinformatics , Robotics Specific Multi -Agent Deep RL, Game Agent Design  Using RL , Robot Control  Using RL , Optimization  Using RL ,  EV Charging Scheduling, Medical Image Processing , 3D Image Processing 2D to 3D Image Registration and Conversion SKILLS Languages Java, Python, C/C++ , System C, X86 Assembly, VHDL, Verilog, JavaScript, HTML 5, CSS, PHP Frameworks & Libraries TensorFlow, Keras , NumPy, TF -Agent, TensorForce, CV 2, Albumentations, Scikit -learn,  PyTorch, Pandas, Matplotlib  Data base s phpMyAdmin,  MySQL, PostgreSQL Computer Engineering  Docker, Linux, Git, GitHub Documentation  LATEX, Office(Word, Excel, PowerPoint) , Google Colab, Jupyter Notebook LANGUAGES Persian  Native English IELTS Academic : 7.5 (C1), Listening: 8.5, Reading: 8, Speaking: 7, Writing: 6.5 TEACHING AND MENTORING Teaching Assistant, Linear Algebra , Instructor : Dr. B. Nasihatkon  (Fall 2023 ) Teaching Assistant, Advanced Progra ming, Instructor: Dr. M. Esnaash ari (Fall 2020 - 2023 ) Teaching Assistant, Hardware -Software Co Design, Instructor: Dr. H. R oodaki  Lavasani  (Spring 2023 ) Teaching Assistant, Microcontroller Programming, Instructor: Dr. H. R oodaki  Lavasani  (Fall 2022 ) Teaching Assistant, Assembly X 86 Programming, Instructor: Dr. B. Nasihatkon (Spring 2020 ) +98 991-239-2747 tanaz.ghahremani@gmail.com  www.linkedin.com/in/tanaz -ghahremani  www. github.com/tanazgh Tanaz Ghahremani -CV 2 RESEARCHES AND PROJECTS EV Charging Scheduling Based on Multi -Agent Reinforcement Learning FEBR UARY  2023  - PRESENT Multi -Agent  Reinforcement Learning, Deep Reinforcement Learning, Python , KNTU EV Charging/Discharging Scheduling Based on Reinforcement Learning  JUNE 2023  - SEPTEMBER 2023   Reinforcement Learning, Deep Reinforcement Learning, Python , KNTU Teeth Detection and Cavity -Restoration Segmentation in X -Ray Images  JUNE  2023  - PRESENT Deep Learning, Computer Vision, Python, Daygan Inte lliDent  Dataset Augmentation Framework using Polygons' Coordination  AUGUST 2023  – SEPTEMBER 2023 Computer Vision, Data Science, Python, Daygan IntelliDent TSP Solution Based on Genetic Algorithm MAY 2023  - PRESENT Meta H euristic , Python , KNTU   CPU Design and Implementation  APRIL  2023  - JUNE 2023   VHDL, Verilog, KNTU  Fire Fighter Robot Design  NOVEMBER 2022  - DECEMBER 2022 System C, Embedded Systems, KNTU Solve TSP U sing Ant Colony  Optimization  Hardware -Software  Co Design  JUNE 2022  - JULY 2022 Optimization, Meta H euristic , Python , SystemC , KNTU Custom Implementation of Tiny YOLOv 3 for Face and Landmarks Detection  JUNE 2022  - JULY 2022 Deep Learning, Computer Vision, Python, KNTU   Pacman  Maze Using  AI (BFS, DFS, A*, UCS)  APRIL 2021  - MAY 2021   Python , KNTU Bomberman, Orbis Game Development  SEPTEMBER 2019  - JUNE 2020   Java, JavaFX, KNTU WORKING EXPERIENCE June  2023 – Present: Computer Vision Developer , Junior , Daygan IntelliDent Working  on medical image processing in dentistry  to develop an application to assist diagnosis of dental diseases in both 2D and 3D  images Head of AI developers team June 2022  – September 2022 Machine Learning  Developer, Intern, TebSoft Contribution in Smart Medical Assistant project Developing application to diagnose disease s from medical history HONORS AND AWARDS  2023      Publishing article  Advanced Deep Learning Based Approach for Tooth Detection and Dental Cavity an d Restoration Segmentation in X -Ray Images ” in ICRoM Conference ( Accepted) 2023   Ranked 5fth in GPA among B.Sc. students at the Computer Engineering Faculty of the K. N.  Toosi  University of Technology   2019   Placed in the top 0.5%  of 160,000  applicants in Iran’s 2019  national engi neering, math, and science exam   CERTIFICATIONS  2023 Reinforcement Learning Specialization , Alberta University, Coursera  2021     Deep Learning Specialization , DeepAI, Coursera "
]
total_similarity = {}
for doc_idx, document in enumerate(documents):
    print(f"User {doc_idx + 1}:")
    print(document)

    preprocessed_document = document.lower()

    total_similarity = {keyword: 0 for keyword in keywords}

    print("Top 5 most related words for each keyword:")
    for keyword, embedding_keyword in zip(keywords, embeddings_keywords):
        relevant_words = []
        for word in set(preprocessed_document.split()):
            embedding_word = model.encode(word, convert_to_tensor=True)
            similarity = util.pytorch_cos_sim(embedding_word.unsqueeze(0), embedding_keyword.unsqueeze(0))
            relevant_words.append((word, similarity.item()))
        top_relevant_words = sorted(relevant_words, key=lambda x: x[1], reverse=True)[:5]
        print(f"Top 5 most relevant words for '{keyword}':")
        for word, similarity in top_relevant_words:
            print(f"{word}: {similarity:.2f}")
            total_similarity[keyword] += similarity / 5
    print()

    print("Total similarity values for each keyword(Between 0 and 1):")
    total_score = 0
    for keyword, similarity in total_similarity.items():
        similarity = similarity
        total_score = total_score + similarity
        print(f"{keyword}: {similarity:.2f}")
    print()
    # print("Total score for this User based on the given kwywords is : ", total_score)
    print()

sorted_dict = dict(sorted(total_similarity.items(), key=lambda item: item[1]))

print(sorted_dict)

user_rates = []
for keyword, similarity in sorted_dict.items():
    user_rates.append(similarity)

user_rates.reverse()

df = pd.read_csv('Dataset (All universities by domain).csv', low_memory=False)

df["interests"] = df["interests"].astype(str)

for i in range(len(df)):
    test = str(df.iloc[i]['interests']).lower()
    df.loc[i, 'interests'] = test

df = df.iloc[:, :10]

array = np.zeros((len(user_rates), len(df)), dtype=int)

total_ranks = []
for i in range(len(df)):
    ranks = []
    for keyword, similarity in sorted_dict.items():
        if keyword in df.iloc[i]["interests"]:
            ranks.append(similarity)
        else:
            ranks.append(0)
    total_ranks.append(sum(ranks))

df.insert(10, "Interest Similarity Score", total_ranks, True)
df = df.sort_values(by=['Interest Similarity Score'], ascending=False)

print(df)

# writer = pd.ExcelWriter('Matching Professors.xlsx')
# df.to_excel(writer)
#
# # save the excel
# writer.save()

# if __name__ == '__main__':
