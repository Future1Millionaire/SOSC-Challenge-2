# AI LOG

## 1. Which tool and model did you use?
- Tool: Ollama desktop
- Model: Qwen2.5-Coder 7B
- Hugging Face link: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct-GGUF

## 2. Which prompt helped you the most and why?

### Prompt

>i code is fine . but i dont want the ai generated response in a single string in directory. How will I display each section separately on the frontend? Can we use Gemini's structured output feature with Pydantic to return all four sections as separate JSON fields in a single API call? Also, let's test it using my actual DocuNest issue details instead of placeholder text.

### Why it helped
  the gemini was returning the entire respponse as a single string, making it difficult to display the individual sections. so using structured JSON output with pydantic was very useful as all the four sections could be accessed separately using a single API call. i understood ow structured responses simplify frontend and backend integration.

## 3. When was the AI wrong? How did you find out and fix it?

 Qwen incorrectly assumed that the Github URL path started with /issues/. I identified it when it retuned an invalid URL error when i gave it my valid issue link of my repo. then i asked it to dry run using urlpare() ans split('/') with indices.then verified the posotions of each terms in the url and corrected the logic 

## 4. Which important decision did you make yourself and why?

I feel testing the backend independently using Postman before connecting it to the frontend was a good decision because I was able to identify backend errors without the confusions from the frontend issues. I checked all the valid URLs, invalid URLs, nonexistent issues and different HTTP status codes, which made  debugging easier and greater confidence during the frontend integration.

