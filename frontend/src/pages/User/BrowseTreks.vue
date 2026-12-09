<template>

    <div class="browse-page">

        <div class="page-header">

            <h1>Browse Treks</h1>

            <p>
                Explore breathtaking trekking destinations across India.
            </p>

        </div>

        <div class="filters">

            <input
                type="text"
                placeholder="Search trek..."
                v-model="searchQuery"
                @keyup.enter="searchTreks"
            >
            <input 
                type="text"
                placeholder="Search by location..."
                v-model="searchQuery"
            >

            <select v-model="selectedDifficulty">
                <option value="">Difficulty</option>
                <option value="Easy">Easy</option>
                <option value="Moderate">Moderate</option>
                <option value="Hard">Hard</option>
            </select>

            <select v-model="seletedDuration">
                <option value="">Duration</option>
                <option value="1-3">1-3 Days</option>
                <option value="4-6">4-6 Days</option>
                <option value="7+">7+ Days</option>
            </select>
            
            <button @click="searchTreks" class="explore-button">
                Explore
            </button>

        </div>

        <div class="trek-grid">

            <TrekCard
                v-for="trek in treks"
                :key="trek.id"
                :trek="trek"
            />

        </div>

    </div>

</template>


<script setup>

import { ref, onMounted } from 'vue'
import TrekCard from '@/components/TrekCard.vue'
import api from '@/services/api'

const treks = ref([])
const searchQuery=ref('')
const selectedDifficulty = ref('')
const selectedDuration = ref('')
const locationFilter=ref('')

const getTreks = async () => {

    try {

        const response = await api.get('/user/treks')

        treks.value = response.data

        console.log("Treks:", treks.value)

    } catch (error) {

        console.error(error)

        alert(
            error.response?.data?.message ||
            "Unable to load treks"
        )
    }
}

const searchTreks=async () => {
    if(!searchQuery.value.trimEnd()){
        getTreks()
        return
    }
    try{
        const response = await api.get('/user/treks/search',{
            params:{
                query: searchQuery.value,
                difficulty:selectedDifficulty.value,
                duration:selectedDuration.value,
                location:locationFilter.value
            }
        })
        treks.value=response.data
    }catch(error){
        if(error.response?.status===404){
            treks.value=[]
            alert("no treks found")
        }
        else{
            console.error(error)
            alert("Unable to serach treks")
        }
    }
}

onMounted(() => {
    getTreks()
})

</script>


<style scoped>

.browse-page{
    padding:35px;
    background:#f4f6f9;
    min-height:100vh;
}

.page-header{
    margin-bottom:30px;
}

.page-header h1{
    font-size:2rem;
    margin-bottom:8px;
}

.page-header p{
    color:#6b7280;
}

.filters{
    display:grid;
    grid-template-columns:2fr 1fr 1fr 1fr;
    gap:20px;
    margin-bottom:35px;
}
.explore-button {
    padding: 12px 28px;
    border: none;
    border-radius: 8px;
    background: #2f6b4f;
    color: white;
    font-size: 16px;
    font-weight: 600;
    cursor: pointer;
    transition: 0.3s ease;
}

.explore-button:hover {
    background: #24543e;
    transform: translateY(-2px);
}

.explore-button:active {
    transform: translateY(0);
}
.filters input,
.filters select{
    padding:14px 18px;
    border:none;
    border-radius:12px;
    background:white;
    box-shadow:0 6px 18px rgba(0,0,0,.05);
    outline:none;
}

.trek-grid{
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:30px;
}

@media(max-width:1100px){

    .trek-grid{
        grid-template-columns:repeat(2,1fr);
    }

}

@media(max-width:768px){

    .filters{
        grid-template-columns:1fr;
    }

    .trek-grid{
        grid-template-columns:1fr;
    }

}
</style>

