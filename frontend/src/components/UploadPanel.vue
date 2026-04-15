<script setup lang="ts">
import { ref } from 'vue'
import { documentService } from '../services/api'

const emit = defineEmits(['upload-success'])
const file = ref<File | null>(null)
const loading = ref(false)

const handleUpload = async () => {
    if (!file.value) return
    loading.value = true
    try {
        const res = await documentService.upload(file.value)
        emit('upload-success', res.data.document_id)
        file.value = null
        alert("File Processed Successfully!")
    } catch (e) {
        alert("Upload failed")
    } finally {
        loading.value = false
    }
}

</script>

<template>
    <section class="bg-white p-6 rounded-xl shadow-sm border border-gray-100">
        <h2 class="text-lg font-semibold mb-4 text-gray-700">1. Ingest Data</h2>
        <div class="flex items-center gap-4 cursor-pointer">
            <input type="file" @change="(e: any) => file = e.target.files[0]" 
                class="block w-full cursor-pointer text-sm text-gray-500 file:mr-4 file:py-2 file:px-4 file:rounded-full file:border-0 file:text-sm file:font-semibold file:bg-blue-50 file:text-blue-700 hover:file:bg-blue-100" />
            <button @click="handleUpload" :disabled="loading" 
                class="bg-blue-600 cursor-pointer text-white px-6 py-2 rounded-lg hover:bg-blue-700 disabled:opacity-50 transition">
                {{ loading ? 'Processing...' : 'Upload' }}
            </button>
        </div>
    </section>
</template>

