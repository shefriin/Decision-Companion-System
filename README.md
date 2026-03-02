### **Understanding of the Problem**

The core problem was to design and build a *Decision Companion System* that helps users make better decisions. The problem statement was intentionally broad and allowed complete freedom in choosing the domain and defining the final output. I understood this as an opportunity to not just build a recommendation tool, but to create a structured system that guides users through a decision-making process. Rather than generating random suggestions, the system needed to evaluate user preferences and constraints in a meaningful way.

Based on this understanding, I chose to build a Travel Destination Chooser. Travel planning involves multiple variables such as budget, safety, region, type of experience (adventure, relaxation, nightlife), and personal history (places already visited). This made it an ideal domain for a decision companion system, as decisions in travel are often subjective and multi-dimensional.


### **Assumptions Made**

While designing the system, I made several assumptions:

* Users may not always provide structured or detailed input.
* Users may give ambiguous or incomplete constraints.
* The system would operate on a predefined dataset rather than real-time global data.
* The focus would be on domestic destinations (within the country), as scaling globally would require a much larger dataset and infrastructure.
* Users would prefer a natural, conversational interaction rather than rigid parameter-based input.

I also assumed that decision-making in travel could be simplified using structured attributes such as budget range, safety index, type of destination (hill station, beach, city), and adventure level.


### **Why I Structured the Solution the Way I Did**

I structured the system as a text-based conversational application instead of a slider-based or form-heavy interface. Initially, the project started with sliders where users could adjust parameters like budget and adventure level. However, I realized that decision-making is often nuanced and subjective. Users may express preferences in different ways, and restricting them to sliders limits flexibility.

A text-based input allows users to describe their requirements naturally. For example:

* “I want a budget-friendly hill station.”
* “Suggest somewhere safe in South India.”
* “I’ve already visited Munnar.”

Since user inputs can vary significantly from person to person, natural language input made the system more adaptable. The output is also presented in text format so users can clearly understand why a destination was recommended.

Architecturally, I separated:

* Dataset handling
* Filtering and ranking logic
* User interaction layer

This modular approach improved maintainability and debugging efficiency.


### **Design Decisions and Trade-offs**

One major design decision was choosing Streamlit for the web interface. It allowed quick prototyping and easy deployment without building a complex frontend.

Another important decision was moving from a static interface (sliders) to a conversational model. This improved usability and aligned better with the idea of a “companion.”

However, there were trade-offs:

* I did not implement high-level AI techniques such as Retrieval-Augmented Generation (RAG) or advanced NLP parsing because the system did not require that level of complexity.
* The dataset is limited in size and scope, meaning recommendations are constrained to predefined destinations.
* The system operates at a rule-based level rather than predictive or learning-based intelligence.

Scaling this to a global level would require:

* A significantly larger dataset
* External APIs for live travel data
* More advanced natural language understanding

I consciously kept the scope realistic for the assessment while ensuring the system remained functional and structured.


### **Edge Cases Considered**

Several edge cases were considered during development:

* No input provided – The system handles empty input without crashing.
* Irrelevant queries – For example, if a user asks for a laptop recommendation, the system recognizes it as outside the travel domain.
* Destinations not in dataset – If a user mentions a place not included in the dataset, the system handles it gracefully instead of failing.
* Very low budget constraints – If no destinations match the given budget, the system provides fallback suggestions.
* Previously visited destinations – If a user mentions they’ve already visited a recommended place, the system can refine the suggestion.

These checks were added after encountering errors during early testing.


### **How to Run the Project**

The project consists of three main interdependent files (this is the fourth refined version of the system):

* app.py – Main Streamlit application file (entry point)
* Supporting dataset file
* Logic/processing file

To run the project:

1. Ensure all three files are in the same directory.
2. Install required dependencies (primarily Streamlit).
3. Open the terminal in the project directory.
4. Run:
    streamlit run app.py

The application will launch in a browser window. All components are interdependent, so removing any file will break execution.


### **What Changed During Development and Why**

The system evolved significantly during development:

* Initially conceptualized as an “answer anything” system
* Refined into a domain-specific travel decision system
* Interface changed from sliders → text-based → conversational
* Improved input validation after debugging crashes
* Enhanced grammar and clarity of system responses

The biggest change was philosophical:
Instead of building another AI chatbot, I built a structured decision-support companion grounded in a curated dataset.


### **Mistakes and Corrections**

Some early mistakes included:

* Insufficient input validation
* System crashes due to unexpected inputs
* Lack of fallback recommendations
* Overly strict filtering logic that returned no results

These were corrected by:

* Adding validation checks
* Implementing default suggestions
* Improving error handling
* Refining filtering conditions

Each debugging cycle made the system more stable and user-friendly.


### **What I Would Improve with More Time**

With more time, I would:

* Expand the dataset to include more destinations and attributes
* Add images for top recommendations to enhance visual engagement
* Improve the UI design to make it more interactive and appealing
* Implement better natural language parsing
* Make the conversation flow more chatbot-like and dynamic
* Add persistent user sessions
* Possibly integrate live travel APIs for real-time pricing and safety data

The long-term goal would be to transform it into a fully interactive travel assistant that behaves like a real conversational bot while maintaining structured decision logic.

