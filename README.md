# IMDB Movie Review Sentiment Analysis

This is a simple project that uses a trained Simple RNN model to predict the sentiment (Positive/Negative) of IMDB movie reviews. The web interface is built using Streamlit.

## Folder Structure

```
simple_rnn_imdb/
│
├── app.py                # Streamlit web app for sentiment prediction
├── simple_rnn_imdb.h5    # Trained Simple RNN model
├── SimpleRNN.ipynb       # Jupyter notebook for model training and exploration
├── requirements.txt      # Python dependencies
├── .gitignore            # Files and folders to ignore in git
└── README.md             # Project documentation
```

## How to Run

1. **Create a virtual environment**  
   Open a terminal in the project folder and run:
   ```
   python -m venv .venv
   ```

2. **Activate the virtual environment**  
   On Windows:
   ```
   .venv\Scripts\activate
   ```
   On macOS/Linux:
   ```
   source .venv/bin/activate
   ```

3. **Install dependencies**  
   ```
   pip install -r requirements.txt
   ```

4. **Start the Streamlit app**  
   ```
   streamlit run app.py
   ```

5. **Use the App**  
   - A browser window will open.
   - Enter a movie review in the text box.
   - Click "Predict Sentiment" to see if the review is Positive or Negative.


