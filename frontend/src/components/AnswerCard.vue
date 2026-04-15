<script setup lang="ts">
defineProps<{ result: any }>()
</script>

<template>
    <div class="bg-indigo-50 p-6 rounded-xl border border-indigo-100 animate-fade-in">
        <div class="flex justify-between items-start mb-4">
            <h3 class="font-bold text-indigo-900">AI Response:</h3>
            <span v-if="result.cached" class="text-xs bg-green-200 text-green-800 px-2 py-1 rounded">From Cache</span>
        </div>
        <p class="text-gray-800 leading-relaxed mb-4">{{ result.answer }}</p>
        
        <div class="border-t border-indigo-200 pt-4">
          <p class="text-sm font-semibold text-indigo-700 mb-2">Sources:</p>
          <ul class="list-disc list-inside text-sm text-gray-600">
            <li v-for="source in result.sources" :key="source" class="truncate">{{ source }}</li>
          </ul>
          <div class="mt-2 text-[10px] text-indigo-400">Relevance Score: {{ result.relevance_score?.toFixed(2) }}</div>
        </div>
    </div>
</template>