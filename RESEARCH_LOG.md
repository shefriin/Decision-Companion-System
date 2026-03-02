CHATGPT PROMPTS:

Problem Statement: Design and build a “Decision Companion System” that helps a user make better decisions. The system should assist a user in evaluating options for a real-world decision of their choice. Your system must work without relying entirely on an AI model. If AI is used, clearly justify its role and limitations. Examples (you are NOT limited to these): Choosing a laptop under a budget Selecting the best candidate for a job role Deciding where to travel within constraints Picking an investment strategy Choosing a tech stack for a startup Core Expectations: Your system must: Accept multiple options Accept criteria (which may have different weights or importance) Process and evaluate options against criteria Provide a ranked recommendation Explain why a particular recommendation was made Beyond this, the design is up to you. You may choose: CLI / Web App / API / Desktop tool Any programming language Any framework Simple or advanced logic You define the depth. We are more interested in your thinking than feature count. Constraints The system should not be a static hard coded comparison. The user should be able to change inputs and get different outcomes. Your logic should be explainable (not a black box). Explain what i should start with, i am thinking of a domain specific System


So lets build a Decision Companion System that focuses on: Deciding where to travel within constraints. with limited time of 10 hours, which of these would be correct choice for the system: CLI / Web App / API / Desktop tool  


so the travel decision system statement looks like this: the system is wholly for one country, here india, the user maybe a foreign or local, so the system must match those to constraints including budget, time, interests, safety, and so on. So lets start with making the system


so the travel decision system statement looks like this: the system is wholly for one country, here india, the user maybe a foreign or local, so the system must match those to constraints including budget, time, interests, safety, and so on. So lets start with making the system


Build 50 quality destinations


generate the csv 


make the decision engine


Build Streamlit app


a chatbot doesnt entirely rely on an ai-system, right? so can you make the system accept inputs from users and give the output in text form as a result as well


give the full code 


there is no sliders or anything here, that is the user gives all required input only through the text and the output is also via text, the output will sort about 5 best destinations for the user and then give the reason as to why first is the best choice for the specific user


so the ui and all is okay. now i want the system to recognize the states as north/ south whatever. For eg. if the user said  "Destinations in kerala", it should look at states correspondingly and answer


there is some problem when inputs become ambigous: for eg. Enter your travel description:
destinations in kerala nightlife under 2000
🏆 Top 5 Recommended Destinations
Alleppey (Kerala) - Score: 1.000
Munnar (Kerala) - Score: 0.000
Wayanad (Kerala) - Score: 0.000
🧠 Why This is the Best Choice
Based on your description:
Top Recommendation: Alleppey (Kerala)
Region: South Estimated Daily Budget: ₹2000 Safety Level: 9/10
This destination scored highest because it strongly matches your stated preferences. It achieved a final weighted score of 1.000, meaning it best satisfies your constraints and interests compared to other options. this is one output but for other: destinations in kerala nightlife under 1500


No destinations match your request., so the output doesnt care about budget at all like this, i want the system to first focus on budget, and then the other constraints as well. Also the system must explain that the available option under this type of budget is like this


explain where i have to make these changes- which file


give full code for the system and correctly as the suggested fix didnt make any new changes and didnt provide alternatives and just gave - No destinations match your request.


the system doesnt understand if it is under or over, for eg. Describe your travel needs in one sentence.
Enter your travel description:
nightlife destinations in kerala above 1500
No destinations are available within ₹1500.
However, the closest available options are:
Munnar (₹1800)
Wayanad (₹1800)
Alleppey (₹2000)
You may consider increasing your budget.


in decison_engine.py , the max_budget is not changed max_budget
NameError: name 'max_budget' is not defined


the system must choose between reccomendations user gives, for eg. -"should i visit munnar or manali for better adventure but limited budget, also give me what other alternatives i have in budget" the system must understand what the user correctly wants and give output as required


error when i give this input: "night life in kerala"                                                 ranked, explanations = engine.recommend( 
    ^^^^^^^^^^^^^^^^^^^^
TypeError: cannot unpack non-iterable NoneType object  
Enter your travel description:
nightlife in kerala


TypeError: cannot unpack non-iterable NoneType object
Traceback:
File "C:\Users\hp\Desktop\data\data1\app.py", line 51, in <module>
    ranked, explanations = engine.recommend(
    ^^^^^^^^^^^^^^^^^^^^


nightlife in kerala
🏆 Top 5 Recommended Destinations
Goa (₹3000) - Score: 1.000
Mumbai (₹4000) - Score: 1.000
Pune (₹3000) - Score: 0.778
Hyderabad (₹2500) - Score: 0.778
Kolkata (₹2500) - Score: 0.667 the list doesnt even give any place in kerala which must be the priority. also give me the full corrected code 


ValueError: not enough values to unpack (expected 3, got 2)
Traceback:
File "C:\Users\hp\Desktop\data\data1\app.py", line 17, in <module>
    constraints, weights, mentioned = parse_user_input(user_text)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


give correct code for all 3 files


Enter your travel description:
budget travel in india
🏆 Top 5 Recommended Destinations
Hampi (Karnataka) - ₹1800 - Score: 0.750
Leh (Ladakh) - ₹3500 - Score: 0.667
Tawang (Arunachal Pradesh) - ₹3000 - Score: 0.667
Manali (Himachal Pradesh) - ₹2500 - Score: 0.583
Munnar (Kerala) - ₹1800 - Score: 0.583 here i dont think the budget part of the user is taken in to value because why does 3500 come as second?


File "C:\Users\hp\Desktop\data\data1\app.py", line 23, in <module>
    ranked, explanations = engine.recommend(
                           ~~~~~~~~~~~~~~~~^
        weights=weights,
        ^^^^^^^^^^^^^^^^
    ...<4 lines>...
        preferred_state=constraints["preferred_state"]
        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    )
    ^
File "C:\Users\hp\Desktop\data\data1\decision_engine.py", line 137, in recommend
    ranked = self.calculate_scores(df, weights)
File "C:\Users\hp\Desktop\data\data1\decision_engine.py", line 31, in calculate_scores
    norm_df = self.normalize(df, scoring_columns)
File "C:\Users\hp\Desktop\data\data1\decision_engine.py", line 16, in normalize
    min_val = df[col].min()
              ~~^^^^^
File "C:\Users\hp\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\frame.py", line 4102, in __getitem__
    indexer = self.columns.get_loc(key)
File "C:\Users\hp\AppData\Local\Programs\Python\Python313\Lib\site-packages\pandas\core\indexes\base.py", line 3812, in get_loc
    raise KeyError(key) from err give full code for all files 



make the system answer questions like: should i go to munnar or manali while i have lower budget. give me other alternatives for it


that worked, but the system again gave wrong answers for this: Enter your travel description:
nightlife in kerala
🏆 Top 5 Recommended Destinations
Goa (₹3000) | Score: 1.000
Mumbai (₹4000) | Score: 1.000
Pune (₹3000) | Score: 0.778
Hyderabad (₹2500) | Score: 0.778
Kolkata (₹2500) | Score: 0.667


so does this do the following as well: o the system must:
Detect named destinations (Munnar, Manali)
Detect preference (“lower budget” → cost minimization)
Compare ONLY those two
Decide winner
Explain why
Suggest other budget-friendly alternatives
We will now implement this cleanly and correctly.


Enter your travel description:
nightlife in kerala under 1500
🏆 Top 5 Recommended Destinations
Alleppey (Kerala) | ₹2000 | Score: 1.000
Munnar (Kerala) | ₹1800 | Score: 0.000
Wayanad (Kerala) | ₹1800 | Score: 0.000
Enter your travel description:
Should I go to Munnar or Manali with lower budget?
Comparison mode not shown here for brevity. why? i need all of the modes for this system


Enter your travel description:
nightlife in kerala under 1500
No destinations under ₹1500. for this input, here no alternatives came


can you make the system to be like a conversation? like after recommending something, the user can give other inputs like i have already visited the place or add some other constraints in the second conversation

update the code to give the why the specific one is choosen as best also, give full code


the system must not give the score visible to the user , the scores must be hidden, but the why must contain other info like, this is the best within your budget, users has suggested much more safety compared to others. and even if other constraints are not mentioned in the user input, while giving why ellaborate on the good part like on things that has more weight as well. give full corected code


Why This Is Recommended
Top recommendation: Alleppey only this much is coming, i need the more description in the why


choose if manali or munnar is better for lower budget
AttributeError: 'TravelDecisionEngine' object has no attribute 'compare_destinations'
Traceback:
File "C:\Users\hp\Desktop\data\data1\app.py", line 25, in <module>
    result = engine.compare_destinations(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^  something happened here and what happened?


choose if manali or munnar is better for lower budget
AttributeError: 'TravelDecisionEngine' object has no attribute 'compare_destinations'
Traceback:
File "C:\Users\hp\Desktop\data\data1\app.py", line 25, in <module>
    result = engine.compare_destinations(
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^  something happened here and what happened?


Enter your travel description:
choose if manali or munnar is better for higher budget
⚖️ Comparison Result
🏆 Better Choice: Munnar (Kerala)
Why this is the better option: • It aligns better with your lower budget preference. • It is more affordable than the alternative. • It offers a stronger overall balance of experiences. • It provides better value considering safety and attractions.
💡 Other Alternatives
Varanasi (Uttar Pradesh) | ₹1800
Wayanad (Kerala) | ₹1800
Hampi (Karnataka) | ₹1800 higher also gets interpreted as lower


give apt output for when the input is like for eg. best laptop in market. like for irrelevant input values


Enter your travel description:
best place in india
⚠️ This system is designed specifically for travel decision-making within India.
Please describe your travel plans, destination preferences, budget, or interests. what happened here again?


input like this gives irreleavant answersEnter your travel description:
choose between munnar and chengannur
🏆 Top Recommended Destinations
Leh (Ladakh) | ₹3500
Munnar (Kerala) | ₹1800
Sundarbans (West Bengal) | ₹2500
Cherrapunji (Meghalaya) | ₹2000
Tawang (Arunachal Pradesh) | ₹3000
🧠 Why This Is Recommended
🏆 Recommended: Leh (Ladakh)
Why this destination stands out: • It offers particularly strong nature experiences. • Overall, it provides a balanced mix of attractions and value.


Explain:
How you started
How your thinking evolved
Alternative approaches considered
Refactoring decisions
Mistakes and corrections
What changed during development and why :Started with thinking of what domain i should take. The first thought was to make something that could answer anything. But the limation was to make a system without relying on AI completely.  Started thinking of domain specific problem, hence though on the laptop decision system. But, since this is something I could have freedom over the whole project, I thought of this Travel Destination Chooser.I thought of numerous other way of decision Companion. The problem statement only specified that the user just need help for better decisions. Hence, very much ambigious. I thought of how many actual decisions were made by already exisiting system. The thought of e-commerce sites already having some kind of bestsellers, which is also a kind of helping users in their decision of buying any products. I talked with people and they told me about the rag(retrieval augmented generation) and other technologies. But this was not used in this assesment as there was no need for me to go that deep for the system i build. the project when started was a slider movement with values entered by user. but then i made it into text based and then conversational. I made the decision of first making the whole - answer anything, but that was just another ai system not a companion. So how this project went was made a dataset for most of the places in the country and made a system on top of that. made many corrections based on errors got and then debugged the sysytem for any crashs. make this whole thing more grammarly correct and elaborate and make this into what the question demands. but not as answer for the question by question. give in paras separately


Include:
Your understanding of the problem
Assumptions made
Why you structured the solution the way you did
Design decisions and trade-offs
Edge cases considered
How to run the project
What you would improve with more time. The problem was to build a decision companion system. The problem statement could be curated to ones wishes and had total freedom of what the final output could be. I chose a travel companion that could make decision for me. I gave my own constraints, hence making the system answer me for specific regions, or for safety index. The system can choose a better option from budget or adventure spot. The system was made to be in a conversational mode for user accessabilty and easy usabilty. I structured this system in a way i thought the system works the best. The user inputs may be ambigous and will differ person to person. So a text based input wuld be a better option. Also the result also would be better understood while through a text format. The architecture diagram is provided for better understanding of the system. Trade-offs include many high level features to embed within the system to go on a global level and even the dataset size to be on a bigger scale. Design decisions worked from slider to user inputing there own natural language. Edge cases considered include when no input is given or when talking about something not at all relevant to the project, for instance a user asking for a laptop recommendation or giving places not in the dataset. the project contains main 3 files, which was the 4th version of the project and are interdependent and related to one another. The app.py is where the web app is getting run. I have used streamlit for the same. so running requires all of the 3 files and running from the app.py. With more time, the dataset would be more likely large, i would incorporate pictures for the top decision, make the ui more engaging and also make this into a project that talks exactly like a bot so that users can easily navigate.  make it in correct grammar and ellaborate it more. give explanaions on the questions with my answer as reference

SEARCH QUERIES:

Streamlit


Github 
https://youtu.be/Ez8F0nW6S-w?si=TBYsDWy1hIwM4Rdl


