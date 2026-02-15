<template>
  <div class="flex h-screen overflow-hidden">
    <!-- 侧边栏导航 -->
    <aside class="w-64 bg-white border-r border-secondary-200 flex flex-col">
      <!-- 系统标题 -->
      <div class="p-4 border-b border-secondary-200">
        <h1 class="text-xl font-bold text-primary-700">
          珠三角地区淡水养殖数字孪生系统
        </h1>
      </div>
      
      <!-- 导航菜单 -->
      <nav class="flex-1 overflow-y-auto p-4">
        <ul class="space-y-2">
          <li>
            <router-link 
              to="/" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"></path>
              </svg>
              <span>仪表盘</span>
            </router-link>
          </li>
          <li>
            <router-link 
              to="/water-quality" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/water-quality' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
              </svg>
              <span>水质监测</span>
            </router-link>
          </li>
          <li>
            <router-link 
              to="/fish-growth" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/fish-growth' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              <span>鱼类生长</span>
            </router-link>
          </li>
          <li>
            <router-link 
              to="/disease-warning" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/disease-warning' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
              </svg>
              <span>疾病预警</span>
            </router-link>
          </li>
          <li>
            <router-link 
              to="/economic-analysis" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/economic-analysis' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 7h8m0 0v8m0-8l-8 8-4-4-6 6"></path>
              </svg>
              <span>经济分析</span>
            </router-link>
          </li>
          <li>
            <router-link 
              to="/simulation" 
              class="nav-link flex items-center space-x-3"
              :class="{ 'nav-link-active': $route.path === '/simulation' }"
            >
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path>
              </svg>
              <span>数字孪生</span>
            </router-link>
          </li>
        </ul>
      </nav>
      
      <!-- 系统信息 -->
      <div class="p-4 border-t border-secondary-200">
        <div class="text-sm text-secondary-500">
          <p>版本: 1.0.0</p>
          <p>© 2024 PRIADT System</p>
        </div>
      </div>
    </aside>
    
    <!-- 主内容区域 -->
    <main class="flex-1 overflow-y-auto bg-secondary-50">
      <!-- 顶部导航栏 -->
      <header class="bg-white border-b border-secondary-200 p-4">
        <div class="flex justify-between items-center">
          <h2 class="text-xl font-semibold">{{ $route.meta.title || '仪表盘' }}</h2>
          <div class="flex items-center space-x-4">
            <button class="btn btn-secondary flex items-center space-x-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z"></path>
              </svg>
              <span>刷新数据</span>
            </button>
            <div class="text-sm text-secondary-500">
              {{ new Date().toLocaleString() }}
            </div>
          </div>
        </div>
      </header>
      
      <!-- 页面内容 -->
      <div class="p-6">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script>
export default {
  name: 'App'
}
</script>

<style scoped>
/* 组件特定样式 */
</style>