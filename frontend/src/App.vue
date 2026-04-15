<script setup lang="ts">
import { ref } from 'vue'
import { queryService } from './services/api';
import UploadPanel from './components/UploadPanel.vue';
import AnswerCard from './components/AnswerCard.vue';

const question = ref("")
const loading = ref(false)
const result = ref(null)

const askQuestion = async () => {
  if(!question.value) return;
  loading.value = true
  try{
    const res = await queryService.ask(question.value)
    result.value = res.data
  }catch(e){
    alert("Failed to get answer")
  }finally{
    loading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen bg-gray-50 p-8 font-sans">
    <div class="max-w-3xl mx-auto space-y-8">
      <header class="text-center">
        <h1 class="text-3xl font-bold text-gray-800">Question Answering</h1>
        <p class="text-gray-500">Internal Logic-based Question Answering System</p>
      </header>

      <UploadPanel />

      <section class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <h2 class="text-lg font-semibold mb-4 text-gray-700">2. Ask Anything</h2>
        <div class="space-y-4">
          <textarea v-model="question" rows="3" placeholder="Enter your question based on the uploaded content..."
            class="w-full p-4 border border-gray-200 rounded-lg focus:ring-2 focus:ring-blue-500 outline-none transition"></textarea>
          <button @click="askQuestion" :disabled="loading"
            class="w-full cursor-pointer bg-indigo-600 text-white py-3 rounded-lg font-semibold hover:bg-indigo-700 disabled:opacity-50 transition">
            {{ loading ? 'Analyzing...' : 'Generate Answer' }}
          </button>
        </div>
      </section>

      <AnswerCard v-if="result" :result="result" />
    </div>
  </div>
</template>