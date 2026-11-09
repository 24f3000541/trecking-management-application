<template>

    <StaffSidebar/>
    
    <div class="main-layout">
    
        <StaffTopbar/>
    
        <RouterView/>
    
    </div>
    
    </template>
    
    <script setup>
    
    import StaffSidebar from "@/components/StaffSidebar.vue"
    import StaffTopbar from "@/components/StaffTopbar.vue"
    import { RouterView } from "vue-router"
    
    </script>
    
    <style scoped>
    
    .main-layout{
        margin-left:260px;
        min-height:100vh;
        background:#f4f6f9;
    }
    
    </style>