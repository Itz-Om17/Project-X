"""
MCQ Generator using Ollama Llama 3.8B - IMPROVED VERSION
Generates Multiple Choice Questions from PDF content with chunking and optimized performance
Features: Better JSON parsing, text chunking, faster processing, handles any PDF data
"""

import os
import sys
import json
import re
from pathlib import Path
from typing import List, Dict, Tuple
import PyPDF2
import requests
from datetime import datetime

# Configuration
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3:8b"
TIMEOUT = 180
CHUNK_SIZE = 2000  # Characters per chunk
CHUNK_OVERLAP = 200  # Overlap between chunks for context


class MCQGenerator:
    """Generate MCQs from PDF using Ollama Llama 3.8B with chunking"""
    
    def __init__(self, model_name: str = MODEL_NAME, api_url: str = OLLAMA_API_URL):
        """Initialize MCQ Generator"""
        self.model_name = model_name
        self.api_url = api_url
        self.extracted_text = ""
        self.chunks = []
        
    def extract_pdf_text(self, pdf_path: str) -> str:
        """Extract text from PDF file - handles all data types"""
        try:
            if not os.path.exists(pdf_path):
                raise FileNotFoundError(f"PDF file not found: {pdf_path}")
            
            text = ""
            metadata = {}
            
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                total_pages = len(pdf_reader.pages)
                
                # Extract metadata
                if pdf_reader.metadata:
                    metadata = {
                        'title': pdf_reader.metadata.get('/Title', 'N/A'),
                        'author': pdf_reader.metadata.get('/Author', 'N/A'),
                        'subject': pdf_reader.metadata.get('/Subject', 'N/A')
                    }
                
                print(f"📄 PDF loaded: {total_pages} pages")
                if metadata['title'] != 'N/A':
                    print(f"   Title: {metadata['title']}")
                
                # Extract text from all pages
                for page_num in range(total_pages):
                    try:
                        page = pdf_reader.pages[page_num]
                        page_text = page.extract_text()
                        if page_text:
                            text += page_text + "\n"
                        
                        # Show progress
                        if (page_num + 1) % 10 == 0:
                            print(f"   Extracted page {page_num + 1}/{total_pages}")
                    except Exception as e:
                        print(f"   ⚠️  Warning: Could not extract page {page_num + 1}: {e}")
                        continue
            
            self.extracted_text = text
            print(f"✅ Text extraction complete: {len(text)} characters, {len(text.split())} words")
            
            return text
        
        except Exception as e:
            print(f"❌ Error extracting PDF: {e}")
            raise
    
    def create_chunks(self) -> List[str]:
        """Create overlapping chunks from extracted text for better processing"""
        if not self.extracted_text:
            raise ValueError("No PDF text extracted. Call extract_pdf_text() first.")
        
        chunks = []
        text = self.extracted_text
        
        # Clean up text
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Create chunks with overlap
        for i in range(0, len(text), CHUNK_SIZE - CHUNK_OVERLAP):
            chunk = text[i:i + CHUNK_SIZE]
            if len(chunk.strip()) > 100:  # Only keep meaningful chunks
                chunks.append(chunk)
        
        self.chunks = chunks
        print(f"📦 Created {len(chunks)} text chunks (size: {CHUNK_SIZE} chars)")
        return chunks
    
    def _clean_json_response(self, response_text: str) -> str:
        """Clean and extract JSON from Ollama response"""
        # Remove markdown code blocks
        response_text = re.sub(r'```json\n?', '', response_text)
        response_text = re.sub(r'```\n?', '', response_text)
        
        # Find JSON object
        json_start = response_text.find('{')
        json_end = response_text.rfind('}')
        
        if json_start == -1 or json_end == -1:
            raise ValueError("No JSON object found in response")
        
        json_str = response_text[json_start:json_end + 1]
        
        # Fix common JSON issues
        # Fix trailing commas
        json_str = re.sub(r',(\s*[}\]])', r'\1', json_str)
        
        # Fix single quotes to double quotes (if needed)
        # Be careful not to break content inside strings
        
        return json_str
    
    def _call_ollama(self, prompt: str) -> str:
        """Call Ollama API with optimized streaming"""
        try:
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.5,  # Lower temperature for more consistent JSON
                "num_predict": 2000,  # Limit output length
            }
            
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=TIMEOUT
            )
            print("\n--- OLLAMA RAW RESPONSE DEBUG ---")
            print("Status Code:", response.status_code)
            print("Reason:", response.reason)
            print("Headers:", response.headers)
            print("URL:", response.url)
            print("\nRaw Text:\n", response.text[:1000])  # limit to avoid flooding
            print("\n--- END DEBUG ---\n")
            if response.status_code != 200:
                raise Exception(f"Ollama API error: {response.status_code}")
            
            result = response.json()
            return result.get('response', '')
        
        except requests.exceptions.ConnectionError:
            print("❌ Error: Cannot connect to Ollama at localhost:11434")
            print("   Make sure Ollama is running: ollama run llama3:8b")
            raise
        except Exception as e:
            print(f"❌ Error calling Ollama: {e}")
            raise
    
    def generate_mcqs(
        self,
        num_questions: int = 5,
        difficulty: str = "medium",
        use_chunks: bool = True
    ) -> List[Dict]:
        """Generate MCQs with optimized chunking strategy"""
        
        if not self.extracted_text:
            raise ValueError("No PDF text extracted. Call extract_pdf_text() first.")
        
        if difficulty not in ["easy", "medium", "hard"]:
            raise ValueError("Difficulty must be 'easy', 'medium', or 'hard'")
        
        if num_questions not in [5, 10, 20]:
            raise ValueError("Number of questions must be 5, 10, or 20")
        
        print(f"\n📝 Generating {num_questions} {difficulty.upper()} MCQs...")
        
        # Use chunking for better quality
        if use_chunks and not self.chunks:
            self.create_chunks()
        
        # Select best chunks based on content diversity
        if use_chunks and self.chunks:
            # Use distributed chunks for variety
            num_chunks = min(3, len(self.chunks))
            chunk_indices = [int(i * len(self.chunks) / num_chunks) for i in range(num_chunks)]
            selected_text = " ".join([self.chunks[i] for i in chunk_indices])
        else:
            # Use first 3000 characters if no chunks
            selected_text = self.extracted_text[:3000]
        
        # Optimized prompt for better JSON output
        prompt = f"""You are an expert educator creating multiple choice questions.

IMPORTANT: Return ONLY valid JSON. No markdown, no extra text.

Context from document:
{selected_text}

Generate exactly {num_questions} multiple choice questions at {difficulty.upper()} difficulty level.

Return response in this exact JSON format:
{{
  "questions": [
    {{
      "question": "Question text?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option A",
      "explanation": "Explanation here"
    }}
  ]
}}

Difficulty guidelines:
- EASY: Direct facts from text, simple vocabulary
- MEDIUM: Requires some inference and understanding
- HARD: Requires analysis, synthesis, and critical thinking

Rules:
1. Each question must have exactly 4 options
2. Only one correct answer
3. All options should be plausible
4. Explanations should be concise (1-2 sentences)
5. Return ONLY the JSON object, nothing else"""
        
        print(f"🤖 Calling Ollama ({self.model_name})...")
        response_text = self._call_ollama(prompt)
        
        try:
            # Clean response
            json_str = self._clean_json_response(response_text)
            
            # Parse JSON
            mcqs_data = json.loads(json_str)
            questions = mcqs_data.get('questions', [])
            
            if not questions:
                raise ValueError("No questions found in parsed JSON")
            
            print(f"✅ Generated {len(questions)} MCQs successfully")
            return questions
        
        except json.JSONDecodeError as e:
            print(f"⚠️  JSON parsing error: {e}")
            print(f"   Attempting fallback parsing...")
            
            # Fallback: Try to extract questions manually
            try:
                questions = self._fallback_parse_questions(response_text)
                if questions:
                    print(f"✅ Recovered {len(questions)} MCQs with fallback parser")
                    return questions
                else:
                    raise ValueError("Fallback parsing also failed")
            except Exception as fallback_error:
                print(f"❌ Fallback parsing failed: {fallback_error}")
                print(f"Raw response (first 800 chars):\n{response_text[:800]}")
                raise
    
    def _fallback_parse_questions(self, response_text: str) -> List[Dict]:
        """Fallback parser to extract questions if JSON parsing fails"""
        questions = []
        
        # Try to find question patterns
        q_pattern = r'"question"\s*:\s*"([^"]+)"'
        o_pattern = r'"options"\s*:\s*\[(.*?)\]'
        c_pattern = r'"correct_answer"\s*:\s*"([^"]+)"'
        e_pattern = r'"explanation"\s*:\s*"([^"]+)"'
        
        questions_text = re.split(r'\},\s*\{', response_text)
        
        for q_text in questions_text:
            try:
                q_match = re.search(q_pattern, q_text)
                o_match = re.search(o_pattern, q_text)
                c_match = re.search(c_pattern, q_text)
                e_match = re.search(e_pattern, q_text)
                
                if all([q_match, o_match, c_match, e_match]):
                    options_str = o_match.group(1)
                    options = re.findall(r'"([^"]+)"', options_str)
                    
                    if len(options) >= 4:
                        question = {
                            "question": q_match.group(1),
                            "options": options[:4],
                            "correct_answer": c_match.group(1),
                            "explanation": e_match.group(1)
                        }
                        questions.append(question)
            except Exception:
                continue
        
        return questions
    
    def save_mcqs_to_file(self, mcqs: List[Dict], filename: str = None, format: str = "json") -> str:
        """Save MCQs to file (JSON or other formats)"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"mcqs_{timestamp}.{format}"
        
        try:
            if format == "json":
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(mcqs, f, indent=2, ensure_ascii=False)
            
            elif format == "txt":
                with open(filename, 'w', encoding='utf-8') as f:
                    for idx, mcq in enumerate(mcqs, 1):
                        f.write(f"Q{idx}: {mcq['question']}\n")
                        for i, opt in enumerate(mcq['options'], 1):
                            f.write(f"   {chr(64+i)}) {opt}\n")
                        f.write(f"   Answer: {mcq['correct_answer']}\n")
                        f.write(f"   Explanation: {mcq['explanation']}\n\n")
            
            print(f"💾 MCQs saved to: {filename}")
            return filename
        
        except Exception as e:
            print(f"❌ Error saving file: {e}")
            raise
    
    def display_mcqs(self, mcqs: List[Dict]) -> None:
        """Display MCQs in readable format"""
        print("\n" + "="*80)
        print("GENERATED MCQs".center(80))
        print("="*80 + "\n")
        
        for idx, mcq in enumerate(mcqs, 1):
            print(f"Q{idx}: {mcq['question']}\n")
            
            for i, option in enumerate(mcq['options'], 1):
                print(f"   {chr(64+i)}) {option}")
            
            print(f"\n   ✓ Correct Answer: {mcq['correct_answer']}")
            print(f"   📌 Explanation: {mcq['explanation']}\n")
            print("-" * 80 + "\n")
    
    def export_to_csv(self, mcqs: List[Dict], filename: str = None) -> str:
        """Export MCQs to CSV format"""
        import csv
        
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"mcqs_{timestamp}.csv"
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(['Question', 'Option A', 'Option B', 'Option C', 'Option D', 'Correct Answer', 'Explanation'])
                
                for mcq in mcqs:
                    options = mcq['options'] + [''] * (4 - len(mcq['options']))  # Pad if less than 4
                    writer.writerow([
                        mcq['question'],
                        *options[:4],
                        mcq['correct_answer'],
                        mcq['explanation']
                    ])
            
            print(f"📊 MCQs exported to CSV: {filename}")
            return filename
        
        except Exception as e:
            print(f"❌ Error exporting CSV: {e}")
            raise


def interactive_mode():
    """Interactive command-line mode"""
    
    print("\n" + "="*80)
    print("MCQ GENERATOR - Ollama Llama 3.8B [IMPROVED VERSION]".center(80))
    print("="*80 + "\n")
    
    # User inputs
    pdf_path = input("📁 Enter PDF file path: ").strip()
    
    print("\n🎯 Select Difficulty Level:")
    print("   1. Easy")
    print("   2. Medium")
    print("   3. Hard")
    difficulty_choice = input("Enter choice (1-3): ").strip()
    
    difficulty_map = {"1": "easy", "2": "medium", "3": "hard"}
    difficulty = difficulty_map.get(difficulty_choice, "medium")
    
    print("\n📊 Select Number of Questions:")
    print("   1. 5 questions")
    print("   2. 10 questions")
    print("   3. 20 questions")
    num_choice = input("Enter choice (1-3): ").strip()
    
    num_map = {"1": 5, "2": 10, "3": 20}
    num_questions = num_map.get(num_choice, 5)
    
    print("\n💾 Select Output Format:")
    print("   1. JSON (default)")
    print("   2. Text file")
    print("   3. CSV")
    format_choice = input("Enter choice (1-3, default=1): ").strip()
    
    format_map = {"1": "json", "2": "txt", "3": "csv"}
    output_format = format_map.get(format_choice, "json")
    
    try:
        # Initialize generator
        generator = MCQGenerator()
        
        # Extract PDF text
        print("\n🔍 Extracting PDF content...")
        generator.extract_pdf_text(pdf_path)
        
        # Generate MCQs
        mcqs = generator.generate_mcqs(
            num_questions=num_questions,
            difficulty=difficulty,
            use_chunks=True
        )
        
        if mcqs:
            # Display MCQs
            generator.display_mcqs(mcqs)
            
            # Save to file
            if output_format == "csv":
                output_file = generator.export_to_csv(mcqs)
            else:
                output_file = generator.save_mcqs_to_file(mcqs, format=output_format)
            
            print(f"\n✨ Process completed successfully!")
            print(f"📁 Output saved to: {output_file}")
        else:
            print("❌ No MCQs were generated")
    
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main():
    """Main entry point"""
    if len(sys.argv) > 1:
        # CLI mode
        pdf_path = sys.argv[1]
        difficulty = sys.argv[2] if len(sys.argv) > 2 else "medium"
        num_questions = int(sys.argv[3]) if len(sys.argv) > 3 else 5
        
        try:
            generator = MCQGenerator()
            generator.extract_pdf_text(pdf_path)
            mcqs = generator.generate_mcqs(num_questions, difficulty, use_chunks=True)
            generator.display_mcqs(mcqs)
            generator.save_mcqs_to_file(mcqs)
        except Exception as e:
            print(f"❌ Error: {e}")
            sys.exit(1)
    else:
        # Interactive mode
        interactive_mode()


if __name__ == "__main__":
    main()