import re
import nltk
from nltk.corpus import stopwords

# Download stopwords if not already present
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

def clean_resume(resume_text):
    # Convert to lowercase
    resume_text = resume_text.lower()
    # Remove URLs
    resume_text = re.sub('http\S+\s*', ' ', resume_text)
    # Remove RT and cc
    resume_text = re.sub('RT|cc', ' ', resume_text)
    # Remove hashtags
    resume_text = re.sub('#\S+', ' ', resume_text)
    # Remove mentions
    resume_text = re.sub('@\S+', '  ', resume_text)
    # Remove punctuations
    resume_text = re.sub('[%s]' % re.escape("""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""), ' ', resume_text)
    # Remove non-ascii characters
    resume_text = re.sub(r'[^\x00-\x7f]', r' ', resume_text)
    # Remove extra whitespaces
    resume_text = re.sub('\s+', ' ', resume_text)
    
    # Remove stopwords
    resume_text = " ".join([word for word in resume_text.split() if word not in stop_words])
    
    return resume_text.strip()
