/**
 * ZhuqueTech API — TypeScript Usage Examples
 * Requires: npm install openai
 * 
 * Get your API key at @zhuque_api_bot
 */

import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://api.deepseek.com/v1",
  apiKey: "sk-your-key-here",
});

// ============ Basic Chat ============
async function basicChat() {
  const response = await client.chat.completions.create({
    model: "deepseek-v4-pro",
    messages: [
      { role: "system", content: "You are a helpful translator." },
      { role: "user", content: "Translate 'Hello' to Spanish" },
    ],
  });
  return response.choices[0]?.message?.content;
}

// ============ Streaming ============
async function streamChat() {
  const stream = await client.chat.completions.create({
    model: "deepseek-v4-flash",
    messages: [{ role: "user", content: "Write a haiku" }],
    stream: true,
  });
  for await (const chunk of stream) {
    process.stdout.write(chunk.choices[0]?.delta?.content || "");
  }
}

// ============ Main ============
async function main() {
  console.log("=== Basic Chat ===");
  console.log(await basicChat());
  console.log("\n=== Streaming ===");
  await streamChat();
}

main().catch(console.error);
