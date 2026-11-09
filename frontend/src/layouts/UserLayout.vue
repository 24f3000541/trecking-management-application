<template>
<Sidebar />
<div class="mainLayout">
    <TopBar />
    <RouterView />
</div>

</template>

<script setup>
import Sidebar from '@/components/Sidebar.vue';
import TopBar from '@/components/TopBar.vue';
</script>

<style scoped>
.mainLayout{
    margin-left: 260px;
}
</style>
