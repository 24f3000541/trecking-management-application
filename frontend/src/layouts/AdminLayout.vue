<template>

    <AdminSidebar/>
    
    <div class="main-layout">
    
        <AdminTopbar/>
    
        <RouterView/>
    
    </div>
    
    </template>
    
    <script setup>
    
    import AdminSidebar from '@/components/AdminSidebar.vue'
    import AdminTopbar from '@/components/AdminTopbar.vue'
    import { RouterView } from 'vue-router'
    
    </script>
    
    <style scoped>
    
    .main-layout{
        margin-left:260px;
        background:#f4f6f9;
        min-height:100vh;
    }
    
    </style>