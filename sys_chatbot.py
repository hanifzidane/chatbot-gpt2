from transformers import AutoTokenizer, AutoModelForCausalLM
import torch
import pandas as pd
from datetime import datetime

# ===================== LOAD MODEL & TOKENIZER =====================
tokenizer = AutoTokenizer.from_pretrained("openai-community/gpt2")
model = AutoModelForCausalLM.from_pretrained("openai-community/gpt2")

# ===================== CHAT HISTORY GLOBAL =====================
chat_history_ids = None

# ===================== FUNSI CHATBOT =====================
def chatbot_local(user_input, max_length=100):
    """
    Fungsi untuk menghasilkan jawaban chatbot menggunakan GPT2 lokal
    dengan attention_mask agar stabil
    """
    global chat_history_ids

    # Encode input user + EOS token
    new_user_input_ids = tokenizer.encode(user_input + tokenizer.eos_token, return_tensors="pt")
    attention_mask = torch.ones_like(new_user_input_ids)  # tambahkan attention_mask

    # Gabungkan dengan chat history
    if chat_history_ids is not None:
        bot_input_ids = torch.cat([chat_history_ids, new_user_input_ids], dim=-1)
        bot_attention_mask = torch.cat([torch.ones_like(chat_history_ids), attention_mask], dim=-1)
    else:
        bot_input_ids = new_user_input_ids
        bot_attention_mask = attention_mask

    # Generate output
    chat_history_ids = model.generate(
        bot_input_ids,
        attention_mask=bot_attention_mask,
        max_length=bot_input_ids.shape[-1] + max_length,
        pad_token_id=tokenizer.eos_token_id,
        do_sample=True,
        top_k=50,
        top_p=0.95
    )

    # Decode output
    bot_response = tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
    return bot_response

# ===================== LOG CHAT =====================
def log_chat(user_input, bot_response, filename="chat_history.csv"):
    """
    Menyimpan riwayat chat ke CSV
    """
    df = pd.DataFrame([{
        "timestamp": datetime.now(),
        "user": user_input,
        "bot": bot_response
    }])
    try:
        df_existing = pd.read_csv(filename)
        df_existing = pd.concat([df_existing, df], ignore_index=True)
        df_existing.to_csv(filename, index=False)
    except FileNotFoundError:
        df.to_csv(filename, index=False)
