# 🚀 Agentic AI Practical Examples - Complete Guide

**Simple English Guide for Learning AI with Gemini**

This project has 3 complete notebooks that teach you how to use AI (Gemini) for different tasks. Everything is ready to use!

## 📚 What You Will Learn

### 1. **Structured Outputs** - Getting Organized Data from AI
**File:** `1_Structured_Outputs_JSON_Prompt_Engineering.ipynb`

**What it does:**
- Teaches you how to get AI to give you organized data (like a table)
- Shows how to make AI follow specific rules
- Fixes errors automatically

**What you will get:**
- Email analysis (who sent it, what's important, what to do)
- Meeting summaries (who attended, what was decided)
- Code reviews (is the code good, what to improve)

### 2. **Multimodal AI** - Working with Text and Sound
**File:** `2_Multimodal_AI_Text_and_Sound.ipynb`

**What it does:**
- Analyzes text (sentiment, important words, translation)
- Processes audio (music, speech, sounds)
- Combines text and audio analysis

**What you will get:**
- Text analysis (is it positive or negative, what are the key points)
- Audio analysis (what type of sound, frequency analysis)
- Combined analysis (do text and audio match?)

### 3. **Image Generation** - Creating and Analyzing Images
**File:** `3_Image_Generation_Gemini_Imagen.ipynb`

**What it does:**
- Creates detailed image descriptions
- Analyzes image styles and composition
- Generates creative prompts for image creation

**What you will get:**
- Image descriptions (what's in the image, colors, style)
- Style analysis (artistic style, mood, composition)
- Creative prompts (for making your own images)

## 🛠️ How to Install and Run (Step by Step)

### Step 1: Download the Files
1. Download all files to your computer
2. Put them in a folder called "Agentic AI Practical"

### Step 2: Install Python (if not installed)
1. Go to [python.org](https://python.org)
2. Download Python 3.8 or newer
3. Install it on your computer

### Step 3: Install Required Packages
Open your terminal/command prompt and type:

```bash
pip install -r requirements.txt
```

**What this installs:**
- `google-generativeai` - For using Gemini AI
- `python-dotenv` - For managing settings
- `numpy` - For math operations
- `matplotlib` - For creating graphs
- `librosa` - For audio processing
- `soundfile` - For audio files
- `Pillow` - For image processing
- `jupyter` - For running notebooks

### Step 4: Verify Setup
Run this command to check if everything is working:
```bash
python setup_check.py
```

**What you will see when setup works:**
```
🚀 Agentic AI Practical Examples - Setup Check
==================================================
🐍 Checking Python version...
✅ Python 3.11.7 is compatible!

📦 Installing required packages...
✅ All packages installed successfully!

🔍 Testing imports...
✅ Standard library: OK
✅ Google Generative AI: OK
✅ NumPy: OK
✅ Matplotlib: OK
✅ Pillow: OK

🧪 Testing basic functionality...
   Test 1: ✅
   Test 2: ✅
   Test 3: ✅
✅ Basic functionality works!

🔑 Checking API key...
✅ API key format is correct!

==================================================
📋 SETUP SUMMARY
==================================================
Python Version: ✅ PASS
Package Installation: ✅ PASS
Import Test: ✅ PASS
Basic Functionality: ✅ PASS
API Key: ✅ PASS

==================================================
🎉 ALL CHECKS PASSED!

🚀 You're ready to start!
```

### Step 5: Start Jupyter Notebook
In your terminal, type:
```bash
jupyter notebook
```

This will open your web browser with Jupyter.

### Step 6: Open a Notebook
1. Click on any notebook file (`.ipynb`)
2. Click on the first cell
3. Press `Shift + Enter` to run the cell
4. Continue running cells one by one

## 🎯 Expected Outputs (What You Will See)

### When You Run the First Cell of Any Notebook:

**You will see:**
```
✅ Gemini API configured successfully!
✅ Audio processing libraries loaded!  (for Notebook 2)
✅ Image processing libraries loaded!   (for Notebook 3)
```

**This means:**
- Your API key is working correctly
- All required packages are installed
- You're ready to start learning!

### Notebook 1: Structured Outputs

**Code: Basic JSON Output**
```python
result = get_basic_json_output("What is the capital of France?")
print("Basic JSON Output:")
print(json.dumps(result, indent=2))
```

**Output:**
```json
{
  "result": "Paris",
  "confidence": 0.95,
  "timestamp": "2024-01-01T00:00:00Z"
}
```

**Code: Email Analysis**
```python
email_content = """
From: john.doe@company.com
To: team@company.com
Subject: Urgent: Project Deadline Extension Needed

Hi Team,
We need to extend the project deadline by two weeks due to technical challenges.
The main issues are:
1. Database migration is taking longer than expected
2. Third-party API integration has compatibility issues
3. Testing phase revealed some critical bugs
"""

email_analysis = json_engineer.create_email_analysis(email_content)
print("Email Analysis:")
print(json.dumps(email_analysis, indent=2))
```

**Output:**
```json
{
  "sender": "john.doe@company.com",
  "recipient": "team@company.com",
  "subject": "Urgent: Project Deadline Extension Needed",
  "priority": "high",
  "sentiment": "concerned",
  "action_required": true,
  "key_points": [
    "Database migration delays",
    "API integration issues", 
    "Critical bugs found"
  ],
  "suggested_response": "Acknowledge the issues and discuss timeline adjustments"
}
```

**Code: Meeting Summary**
```python
meeting_notes = """
Weekly Team Standup - January 15, 2024
Attendees: Alice, Bob, Charlie, Diana

Agenda:
1. Project Status Update
   - Alice: Frontend development 80% complete
   - Bob: Backend API integration in progress
   - Charlie: Database optimization completed
   - Diana: Testing framework setup done

2. Blockers and Issues
   - API rate limiting causing delays
   - Need approval for additional server resources
"""

meeting_summary = json_engineer.create_meeting_summary(meeting_notes)
print("Meeting Summary:")
print(json.dumps(meeting_summary, indent=2))
```

**Output:**
```json
{
  "meeting_title": "Weekly Team Standup",
  "date": "January 15, 2024",
  "attendees": ["Alice", "Bob", "Charlie", "Diana"],
  "agenda_items": [
    {
      "item": "Project Status Update",
      "discussion": "Team members reported progress on their tasks",
      "decision": "Continue current development pace",
      "action_items": ["Complete frontend by next week", "Resolve API issues"]
    }
  ],
  "next_meeting": "January 22, 2024 at 10 AM",
  "overall_outcome": "Good progress, some blockers need attention"
}
```

### Notebook 2: Multimodal AI

**Code: Text Sentiment Analysis**
```python
sample_text = """
I'm absolutely thrilled about the new AI developments! The recent breakthroughs 
in multimodal AI are truly revolutionary. However, I'm also concerned about 
the potential job displacement and ethical implications.
"""

sentiment_result = text_processor.analyze_sentiment(sample_text)
print("Sentiment Analysis:")
print(json.dumps(sentiment_result, indent=2))
```

**Output:**
```json
{
  "overall_sentiment": "mixed",
  "confidence": 0.87,
  "emotional_categories": {
    "joy": 0.3,
    "concern": 0.6,
    "hope": 0.4,
    "fear": 0.2
  },
  "key_phrases": [
    "thrilled about AI developments",
    "concerned about job displacement",
    "ethical implications"
  ],
  "suggestions_for_improvement": "Consider addressing concerns about job displacement"
}
```

**Code: Audio Feature Analysis**
```python
# Create sample audio
sample_audio, sample_rate = audio_processor.create_sample_audio(duration=3.0)
print(f"Created audio sample: {len(sample_audio)} samples at {sample_rate} Hz")

# Analyze audio features
audio_features = audio_processor.analyze_audio_features(sample_audio, sample_rate)
print("Audio Features:")
print(json.dumps(audio_features, indent=2))
```

**Output:**
```json
{
  "duration": 3.0,
  "sample_rate": 22050,
  "rms_energy": 0.15,
  "zero_crossing_rate": 0.02,
  "spectral_centroid_mean": 1200.5,
  "spectral_centroid_std": 150.3,
  "mfcc_mean": [0.1, -0.2, 0.3, -0.1, 0.4, -0.3, 0.2, -0.1, 0.3, -0.2, 0.1, -0.1, 0.2],
  "mfcc_std": [0.05, 0.08, 0.12, 0.06, 0.15, 0.09, 0.07, 0.04, 0.11, 0.06, 0.03, 0.05, 0.08],
  "chroma_mean": [0.1, 0.2, 0.15, 0.3, 0.25, 0.2, 0.18, 0.22, 0.19, 0.16, 0.14, 0.17],
  "spectral_rolloff_mean": 2500.7
}
```

**Code: Audio Description Generation**
```python
audio_description = audio_processor.generate_audio_description(audio_features)
print("Audio Description:")
print(audio_description)
```

**Output:**
```
This audio sample appears to be a musical tone with multiple harmonic frequencies. 
The spectral analysis shows a fundamental frequency around 440 Hz (A4 note) with 
harmonics at 880 Hz and 1320 Hz. The audio has moderate energy levels and shows 
characteristics typical of a synthesized musical instrument. The frequency content 
suggests this could be used for musical applications, sound effects, or audio 
testing purposes. The clean harmonic structure indicates good audio quality with 
minimal distortion.
```

**Code: Audio Visualization**
```python
audio_processor.create_audio_visualization(sample_audio, sample_rate)
```

**Output:** You will see 3 graphs:
1. **Audio Waveform** - Shows the sound wave over time
2. **Frequency Spectrum** - Shows which frequencies are present  
3. **Spectrogram** - Shows how frequencies change over time

**Code: Multimodal Analysis**
```python
sample_text = """
The music was absolutely beautiful! The gentle melody flowed like a peaceful stream, 
creating a sense of tranquility and calm. The soft harmonies and delicate instrumentation 
brought tears to my eyes.
"""

multimodal_result = multimodal_analyzer.analyze_multimodal_content(sample_text, audio_features)
print("Multimodal Analysis:")
print(json.dumps(multimodal_result, indent=2))
```

**Output:**
```json
{
  "overall_mood": "peaceful and emotional",
  "consistency_score": 0.85,
  "text_emotion": "positive, peaceful, emotional",
  "audio_characteristics": "musical, harmonic, moderate energy",
  "content_type": "music appreciation",
  "quality_assessment": "high coherence between text and audio",
  "recommendations": "Perfect match for meditation or relaxation content"
}
```

### Notebook 3: Image Generation

**Code: Image Description Generation**
```python
concept = "A futuristic cityscape at sunset"
description = image_generator.generate_image_description(concept)
print("Image Description:")
print(json.dumps(description, indent=2))
```

**Output:**
```json
{
  "visual_elements": "Futuristic cityscape with tall buildings, flying vehicles, and neon lights",
  "color_palette": "Warm oranges, deep purples, electric blues, and golden highlights",
  "style": "Photorealistic with sci-fi elements",
  "mood": "Mysterious and dramatic",
  "composition": "Rule of thirds with sunset lighting",
  "technical_specs": "High resolution, detailed textures, atmospheric perspective",
  "emotional_impact": "Awe-inspiring and futuristic",
  "use_cases": "Sci-fi movies, video games, concept art, book covers"
}
```

**Code: Optimized Prompt Creation**
```python
optimized_prompt = image_generator.create_image_prompt(
    concept="A serene mountain lake",
    style="photorealistic",
    mood="peaceful"
)
print("Optimized Prompt:")
print(optimized_prompt)
```

**Output:**
```
A serene mountain lake, photorealistic style, peaceful mood, crystal clear water reflecting 
snow-capped peaks, soft morning light, mist rising from the water surface, pine trees 
surrounding the shore, calm and tranquil atmosphere, high resolution, detailed textures, 
natural color palette with blues and greens, rule of thirds composition, professional 
photography quality, 4K resolution, perfect for wallpapers and nature photography.
```

**Code: Image Analysis**
```python
# Create sample image
sample_image = image_analyzer.create_sample_image(800, 600)
print(f"Created sample image: {sample_image.size}")

# Analyze image composition
composition_analysis = image_analyzer.analyze_image_composition(sample_image)
print("Composition Analysis:")
print(json.dumps(composition_analysis, indent=2))
```

**Output:**
```json
{
  "rule_of_thirds": "Well applied with geometric shapes positioned at intersection points",
  "color_harmony": "Good balance of warm and cool colors with gradient effect",
  "visual_balance": "Stable composition with centered elements",
  "focal_points": "Elliptical shape and rectangular frame create visual interest",
  "overall_quality": "High",
  "suggestions_for_improvement": "Consider adding more foreground elements for depth",
  "technical_assessment": {
    "brightness": 127.5,
    "contrast": 85.2,
    "edge_density": 0.15,
    "aspect_ratio": 1.33
  }
}
```

**Code: Image Caption Generation**
```python
caption = image_analyzer.generate_image_caption(sample_image)
print("Image Caption:")
print(caption)
```

**Output:**
```
"A mesmerizing gradient artwork featuring warm sunset colors transitioning to cool blues, 
with elegant geometric shapes creating visual harmony. Perfect for modern interior design 
and digital art collections. #abstractart #gradient #geometric #modernart #designinspiration"
```

**Code: Creative Applications**
```python
theme = "Ocean waves"
styles = ["impressionist", "abstract", "photorealistic"]
artistic_series = creative_generator.create_artistic_series(theme, styles)
print("Artistic Series:")
print(json.dumps(artistic_series, indent=2))
```

**Output:**
```json
{
  "impressionist": {
    "prompt": "Ocean waves in impressionist style, loose brushstrokes, vibrant blues and whites, 
              Claude Monet inspired, soft lighting, artistic interpretation",
    "visual_elements": "Flowing brushstrokes, color mixing, atmospheric effects",
    "color_palette": "Vibrant blues, whites, and sea greens",
    "mood": "Dynamic and artistic",
    "technical_specs": "Oil painting style, textured brushwork, impressionist technique"
  },
  "abstract": {
    "prompt": "Abstract ocean waves, geometric shapes, bold colors, modern art style, 
              simplified forms, contemporary interpretation",
    "visual_elements": "Geometric wave patterns, bold color blocks",
    "color_palette": "Electric blues, turquoise, and white",
    "mood": "Modern and energetic",
    "technical_specs": "Digital art style, clean lines, contemporary design"
  },
  "photorealistic": {
    "prompt": "Photorealistic ocean waves, detailed water textures, natural lighting, 
              high resolution, professional photography quality",
    "visual_elements": "Detailed water droplets, realistic foam, natural movement",
    "color_palette": "Natural ocean blues, whites, and aqua",
    "mood": "Calm and natural",
    "technical_specs": "4K resolution, detailed textures, natural lighting"
  }
}
```

**Code: Style Transfer**
```python
style_transfer_prompt = advanced_generator.create_style_transfer_prompt(
    content="A peaceful forest scene",
    target_style="Van Gogh's Starry Night"
)
print("Style Transfer Prompt:")
print(style_transfer_prompt)
```

**Output:**
```
A peaceful forest scene rendered in Van Gogh's Starry Night style, swirling brushstrokes 
creating movement in the trees, vibrant blues and yellows, expressive painting technique, 
thick impasto texture, emotional interpretation of nature, post-impressionist approach, 
dynamic composition with flowing lines, artistic license in color and form, museum quality 
artwork, oil painting technique, expressive and emotional forest landscape.
```

## 🔧 Troubleshooting (Common Problems)

### Problem 1: "Module not found" error
**Solution:**
```bash
pip install google-generativeai python-dotenv numpy matplotlib librosa soundfile Pillow jupyter
```

### Problem 2: API key error
**Solution:**
- The API key is already included in the code
- If you get an error, check your internet connection
- Make sure you have API quota remaining

### Problem 3: Audio processing error
**Solution:**
```bash
pip install librosa soundfile
```

### Problem 4: Image processing error
**Solution:**
```bash
pip install Pillow opencv-python
```

## 📖 How to Use Each Notebook

### For Beginners:
1. **Start with Notebook 1** - Learn basic AI concepts
2. **Run each cell one by one** - Don't skip any
3. **Read the comments** - They explain what each part does
4. **Try changing the examples** - Use your own text/emails

### For Intermediate Users:
1. **Modify the prompts** - Change the text to see different results
2. **Experiment with schemas** - Add new fields to the JSON structure
3. **Try different audio files** - Upload your own audio for analysis

### For Advanced Users:
1. **Use the code in your projects** - Copy functions to your own code
2. **Create custom classes** - Extend the existing functionality
3. **Build applications** - Use these examples as building blocks

## 🎨 Creative Examples You Can Try

### Text Analysis Examples:
- Analyze your emails for sentiment
- Extract important information from documents
- Translate text to different languages
- Summarize long articles

### Audio Analysis Examples:
- Analyze music for mood and genre
- Process speech for emotion detection
- Create audio visualizations
- Generate audio descriptions

### Image Analysis Examples:
- Describe images in detail
- Analyze artistic styles
- Create mood boards
- Generate brand visual concepts

## 🚀 Quick Start Commands

**Install everything:**
```bash
pip install -r requirements.txt
```

**Start Jupyter:**
```bash
jupyter notebook
```

**Run a notebook:**
1. Open the notebook file
2. Click "Run All" or run cells one by one
3. Watch the outputs appear

## 📊 What Each Notebook Teaches

| Notebook | Skill Level | Time to Complete | What You Learn |
|----------|-------------|------------------|----------------|
| 1. Structured Outputs | Beginner | 30 minutes | JSON, Prompt Engineering, Error Handling |
| 2. Multimodal AI | Intermediate | 45 minutes | Text Analysis, Audio Processing, Multimodal Fusion |
| 3. Image Generation | Intermediate | 40 minutes | Image Analysis, Creative Applications, Style Transfer |

## 🎯 Real-World Applications

### Business Use Cases:
- **Email Management**: Automatically categorize and prioritize emails
- **Content Analysis**: Analyze customer feedback and reviews
- **Meeting Documentation**: Create structured meeting summaries
- **Brand Development**: Generate visual concepts and mood boards

### Educational Use Cases:
- **Language Learning**: Translate and analyze text in different languages
- **Music Education**: Analyze musical compositions and styles
- **Art Analysis**: Understand artistic styles and techniques
- **Research**: Process and analyze multimodal data

### Creative Use Cases:
- **Content Creation**: Generate descriptions and captions
- **Design Work**: Create mood boards and visual concepts
- **Music Production**: Analyze audio characteristics
- **Writing**: Get structured feedback on text content

## 🔍 Code Quality Features

### Error Handling:
- ✅ Automatic retry if API fails
- ✅ Clear error messages
- ✅ Fallback options for failed requests

### Validation:
- ✅ JSON structure validation
- ✅ Required field checking
- ✅ Data type verification

### Best Practices:
- ✅ Clean, readable code
- ✅ Good documentation
- ✅ Modular design
- ✅ Production-ready patterns

## 📞 Support and Help

### If You Get Stuck:
1. **Check the error message** - It usually tells you what's wrong
2. **Read the comments** - They explain each step
3. **Try simpler examples first** - Start with basic functions
4. **Check your internet connection** - API calls need internet

### Common Success Messages:
- `✅ Gemini API configured successfully!`
- `✅ Audio processing libraries loaded!`
- `✅ Image processing libraries loaded!`
- `✅ JSON parsing works perfectly!`

## 🎉 Success Indicators

**You know it's working when you see:**
- Green checkmarks (✅) in the output
- JSON data with proper structure
- Graphs and visualizations appearing
- No error messages in red

**Example of successful output:**
```
✅ Gemini API configured successfully!
✅ Audio processing libraries loaded!
Created audio sample: 66150 samples at 22050 Hz
Duration: 3.00 seconds

Audio Features:
{
  "duration": 3.0,
  "sample_rate": 22050,
  "rms_energy": 0.15,
  "spectral_centroid_mean": 1200.5
}
```

## 🏆 Next Steps After Completing

1. **Experiment**: Try your own examples
2. **Modify**: Change the code to do different things
3. **Build**: Use these examples in your own projects
4. **Share**: Show others what you've learned
5. **Learn More**: Explore advanced AI topics

---

**🎯 Ready to Start?**
1. Install the requirements
2. Open Jupyter Notebook
3. Start with Notebook 1
4. Run each cell and see the magic happen!

**Happy Learning! 🚀**