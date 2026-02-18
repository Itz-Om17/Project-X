from transformers import T5Tokenizer, T5ForConditionalGeneration

class QuestionGenerator:
    def __init__(self, model_name="google/flan-t5-base"):
        self.tokenizer = T5Tokenizer.from_pretrained(model_name)
        self.model = T5ForConditionalGeneration.from_pretrained(model_name)

    def generate_descriptive_question(self, context):
        prompt = f"generate question: {context}"
        return self._generate_text(prompt)

    def generate_mcq(self, context):
        prompt = (
            "Generate a multiple choice question with four options "
            "and indicate the correct answer.\n"
            f"Context: {context}"
        )
        return self._generate_text(prompt)

    def _generate_text(self, prompt):
        input_ids = self.tokenizer.encode(
            prompt,
            return_tensors="pt",
            max_length=512,
            truncation=True
        )

        output_ids = self.model.generate(
            input_ids,
            max_length=256,
            min_length=80,
            num_beams=4,
            do_sample=False,
            early_stopping=True,
            no_repeat_ngram_size=3
        )




        return self.tokenizer.decode(
            output_ids[0],
            skip_special_tokens=True
        )
