# 🎓 Yonsei University Civil & Environmental Engineering - Freshman Diagnosis System

---

## 📋 Project Overview

A program that checks **graduation and sophomore year requirements** at the end of freshman year.  
Helps students (especially those considering transfer/double major) avoid missing required courses.

**Key Features:**
- ✅ Royal Blue Yonsei theme design
- ✅ Categorized course selection (no typos!)
- ✅ JSON save/load functionality
- ✅ Real-time credit calculation
- ✅ Sophomore year guidance

---

## 🗂️ File Structure

```
Project Folder/
├── config.py      # Graduation requirements data
├── logic.py       # Diagnosis calculation logic
├── gui_main.py    # GUI executable ⭐ RUN THIS FILE!
└── README.md      # User manual (this file)
```

---

## 🚀 How to Run

### Step 1: File Preparation
Put all 3 files (`config.py`, `logic.py`, `gui_main.py`) in the **same folder**.

### Step 2: Run the Program
```bash
python gui_main.py
```

### Step 3: Use the Interface
1. Enter name and student ID
2. Check completed courses (organized by category)
3. Click "📋 Load Sample Data" to auto-fill Lee Gayoung's course data
4. Select transfer/double major if applicable
5. Click "🚀 RUN GRADUATION REQUIREMENTS DIAGNOSIS"
6. View results in the text area below
7. Click "💾 Save Progress" to save your selections

---

## ✨ Key Features

### 1. Yonsei Royal Blue Theme 🎨
- **Color Scheme**: Yonsei University's official Royal Blue (#003976)
- **Professional Design**: Clean, modern interface with proper spacing
- **Clear Hierarchy**: Important buttons stand out with proper styling

### 2. Categorized Course Selection 📚
Courses are organized into logical groups using **LabelFrame**:
- **Required Foundation**: Christianity, Writing, English, RC101
- **BSM - Mathematics**: Engineering Math, Linear Algebra, etc.
- **BSM - Science**: Physics, Chemistry, Biology + Labs
- **BSM - Information**: Programming, Data Science
- **Major Foundation**: Critical major courses
- **Other Courses**: Electives and additional courses

**Benefits:**
- Easy to find courses
- No typing = No typos
- Better UX (User Experience)

### 3. JSON Save/Load Functionality 💾 **(NEW!)**
**This is a key feature for demonstrating File I/O skills!**

- **Save Button**: Click "💾 Save Progress" to save current selections
- **Auto-Load**: Program automatically loads previously saved data on startup
- **File Format**: JSON (`saved_courses.json`)
- **Saved Data**: Name, Student ID, Career Path, Selected Courses

**Why it matters:**
- File I/O is a core topic in Engineering Information Processing
- Demonstrates practical programming skills
- Makes the program truly useful (persistent storage)

### 4. Comprehensive Diagnosis 🔍
- 🚨 **Major Foundation Courses** (Most Critical!)
- **BSM Credits** by category (Math, Science, Info)
- **Required General Education** check
- **Transfer/Double Major** requirements
- **Sophomore Year Guide** with course recommendations

### 5. Smart Warning System ⚠️
- Critical warnings highlighted with 🚨 emoji
- Popup alerts for missing major foundation courses
- Color-coded messages for better visibility

---

## 🎯 Key Checkpoints

### ⚠️ Most Important: Major Foundation
- **Social Environment Megastructure Planning** OR **Engineering Basic Design**
- At least **1 required** before entering sophomore year!

### BSM (Basic Science & Mathematics)
- **Math**: Engineering Math 1, 2, Linear Algebra, etc.
- **Science**: Physics/Chemistry/Biology + Labs
- **Information**: Engineering Information Processing, Programming
- **Recommended**: 15+ total credits

### Required General Education
- **Writing** (or Advanced Writing)
- **English** (College English or Advanced English)
- **Christianity** (Christianity and Modern Society or Faith and Learning)

---

## 🔧 Tech Stack

- **Python 3.x**
- **tkinter** (Built-in GUI library, no installation needed)
- **json** (Built-in, for save/load feature)
- **Modular Design**: Clean separation of data/logic/UI

---

## 💡 Development Highlights (For Presentation)

### What Makes This Project Stand Out:

1. **Professional Design**
   - Yonsei Royal Blue theme
   - Clean, intuitive interface
   - Organized by categories

2. **File I/O Implementation**
   - JSON save/load feature
   - Demonstrates key programming concept
   - Makes program practically useful

3. **Modular Architecture**
   - `config.py`: Data layer
   - `logic.py`: Business logic layer
   - `gui_main.py`: Presentation layer
   - Easy to maintain and extend

4. **User Experience (UX)**
   - Checkbox selection (no typos)
   - Categorized grouping (easy navigation)
   - Auto-save/load (convenience)
   - Clear visual feedback

5. **Practical Value**
   - Uses real department requirements
   - Provides sophomore year guidance
   - Helps prevent missing critical courses

---

## 🆕 Version 3.0 Features

### New Upgrades:
1. ✅ **English Interface** - No more Korean font issues!
2. ✅ **Royal Blue Theme** - Professional Yonsei design
3. ✅ **Category Grouping** - Better organization with LabelFrames
4. ✅ **JSON Save/Load** - Persistent data storage
5. ✅ **Auto-load** - Automatically loads previous session

### Technical Improvements:
- Removed font dependency issues
- Cleaner code structure
- Better error handling
- More user-friendly messages

---

## 📊 Expected Scoring Points

### Technical Implementation (40%)
- ⭐⭐⭐ **File I/O with JSON** (Key feature!)
- ⭐⭐⭐ Clean modular design
- ⭐⭐ Proper error handling

### User Experience (30%)
- ⭐⭐⭐ Category grouping (excellent UX)
- ⭐⭐ Professional theme design
- ⭐⭐ Auto-save functionality

### Practicality (30%)
- ⭐⭐⭐ Real department requirements
- ⭐⭐ Credit calculation system
- ⭐⭐ Sophomore year guidance

**Total Expected Score: A+ 🎉**

---

## 💡 Presentation Tips

### 1-Minute Demo Script:

1. **(10 sec)** Launch program → Show clean interface
2. **(15 sec)** "This is our graduation requirements checker with Yonsei's Royal Blue theme"
3. **(10 sec)** Click "Load Sample Data" → Checkboxes auto-fill
4. **(10 sec)** Show categorized grouping → "Notice courses are organized by category"
5. **(10 sec)** Click "Run Diagnosis" → Results appear
6. **(10 sec)** Popup warning → "Critical warnings highlighted"
7. **(5 sec)** Click "Save Progress" → Demonstrate save feature
8. **(10 sec)** Technical explanation: "File I/O with JSON, modular design, credit calculation..."

**Total: 80 seconds = Perfect demo! ⏱️**

### Key Points to Emphasize:
- ✅ Professional design (Royal Blue theme)
- ✅ File I/O implementation (JSON save/load)
- ✅ Excellent UX (category grouping)
- ✅ Practical value (real requirements + guidance)

---

## 🔧 System Requirements

- Python 3.6+
- tkinter (built-in with Python)
- No external dependencies!

---

## 📝 Usage Instructions

### For First-Time Users:
1. Run `python gui_main.py`
2. Enter your information
3. Check your completed courses
4. Click "Run Diagnosis"
5. Click "Save Progress" before closing

### For Returning Users:
1. Run `python gui_main.py`
2. Your previous selections auto-load!
3. Update any changes
4. Run diagnosis again
5. Save if needed

---

## 📞 Support

If you encounter any issues:
1. Check that all 3 files are in the same folder
2. Verify Python 3.x is installed
3. Ensure tkinter is available (comes with Python)

---

**Version:** 3.0 (English + Enhanced Features)  
**Last Updated:** December 2024  
**Author:** Lee Gayoung (Class of 2025)  
**Department:** Civil and Environmental Engineering, Yonsei University

---

## 🎓 Final Notes

This project demonstrates:
- Strong programming fundamentals
- Professional software design
- Practical problem-solving skills
- Attention to user experience

Perfect for showcasing in your Engineering Information Processing course! 🚀