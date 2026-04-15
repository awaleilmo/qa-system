import axios from "axios";

const api = axios.create({
    baseURL: "http://localhost:8000/api/v1",
})

export const documentService = {
    upload: (file: File) => {
        const formData = new FormData()
        formData.append('file', file)
        return api.post('/documents/upload', formData)
    }
}

export const queryService = {
    ask: (question: string) => {
        return api.post('/query/ask', { question })
    }
}