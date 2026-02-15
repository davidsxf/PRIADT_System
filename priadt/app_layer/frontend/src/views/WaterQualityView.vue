<template>
  <div>
    <!-- 页面标题 -->
    <div class="mb-6">
      <h1 class="text-2xl font-bold mb-2">水质监测</h1>
      <p class="text-secondary-600">实时监测水质参数，智能预测水质变化趋势</p>
    </div>
    
    <!-- 水质参数卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-6">
      <!-- 温度 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">温度</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 3v1m0 16v1m9-9h-1M4 12H3m15.364 6.364l-.707-.707M6.343 6.343l-.707-.707m12.728 0l-.707.707M6.343 17.657l-.707.707M16 12a4 4 0 11-8 0 4 4 0 018 0z"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">25.2 °C</div>
        <div class="flex items-center">
          <span class="text-success-600 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path>
            </svg>
            0.2 °C
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 20-28 °C</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
      
      <!-- 溶氧 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">溶解氧</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 14l-7 7m0 0l-7-7m7 7V3"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">6.1 mg/L</div>
        <div class="flex items-center">
          <span class="text-success-600 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 10l7-7m0 0l7 7m-7-7v18"></path>
            </svg>
            0.1 mg/L
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 5-8 mg/L</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
      
      <!-- pH值 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">pH值</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">7.0</div>
        <div class="flex items-center">
          <span class="text-secondary-500 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
            </svg>
            0.0
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 6.5-7.5</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
      
      <!-- 氨氮 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">氨氮</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">0.1 mg/L</div>
        <div class="flex items-center">
          <span class="text-secondary-500 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
            </svg>
            0.0
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 0-0.2 mg/L</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
      
      <!-- 亚硝酸盐 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">亚硝酸盐</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">0.05 mg/L</div>
        <div class="flex items-center">
          <span class="text-secondary-500 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
            </svg>
            0.0
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 0-0.1 mg/L</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
      
      <!-- 硝酸盐 -->
      <div class="card">
        <div class="flex items-center justify-between mb-4">
          <h3 class="font-medium">硝酸盐</h3>
          <div class="w-10 h-10 rounded-full bg-primary-100 flex items-center justify-center">
            <svg class="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 012-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path>
            </svg>
          </div>
        </div>
        <div class="text-3xl font-bold mb-2">1.0 mg/L</div>
        <div class="flex items-center">
          <span class="text-secondary-500 flex items-center">
            <svg class="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-.633-1.964-.633-2.732 0L3.34 16c-.77.633.192 3 1.732 3z"></path>
            </svg>
            0.0
          </span>
          <span class="text-secondary-500 text-sm ml-2">较昨日</span>
        </div>
        <div class="mt-4 bg-secondary-50 rounded-md p-3">
          <div class="text-sm text-secondary-600">
            <p>理想范围: 0-5 mg/L</p>
            <p>当前状态: <span class="text-success-600 font-medium">正常</span></p>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 水质趋势图表 -->
    <div class="mb-6">
      <div class="card">
        <div class="flex justify-between items-center mb-4">
          <h3 class="font-medium">水质趋势</h3>
          <div class="flex space-x-2">
            <button class="btn btn-secondary text-sm px-3 py-1">24小时</button>
            <button class="btn btn-primary text-sm px-3 py-1">7天</button>
            <button class="btn btn-secondary text-sm px-3 py-1">30天</button>
          </div>
        </div>
        <div class="h-80 bg-secondary-50 rounded-md flex items-center justify-center">
          <div id="waterQualityTrendChart"></div>
        </div>
      </div>
    </div>
    
    <!-- 水质预测 -->
    <div class="mb-6">
      <div class="card">
        <div class="flex justify-between items-center mb-4">
          <h3 class="font-medium">水质预测</h3>
          <button class="btn btn-primary">预测未来24小时</button>
        </div>
        <div class="h-80 bg-secondary-50 rounded-md flex items-center justify-center">
          <div id="waterQualityPredictionChart"></div>
        </div>
      </div>
    </div>
    
    <!-- 水质异常检测 -->
    <div class="mb-6">
      <div class="card">
        <h3 class="font-medium mb-4">水质异常检测</h3>
        <div class="overflow-x-auto">
          <table class="min-w-full divide-y divide-secondary-200">
            <thead>
              <tr>
                <th class="px-6 py-3 bg-secondary-50 text-left text-xs font-medium text-secondary-500 uppercase tracking-wider">
                  时间
                </th>
                <th class="px-6 py-3 bg-secondary-50 text-left text-xs font-medium text-secondary-500 uppercase tracking-wider">
                  参数
                </th>
                <th class="px-6 py-3 bg-secondary-50 text-left text-xs font-medium text-secondary-500 uppercase tracking-wider">
                  数值
                </th>
                <th class="px-6 py-3 bg-secondary-50 text-left text-xs font-medium text-secondary-500 uppercase tracking-wider">
                  状态
                </th>
                <th class="px-6 py-3 bg-secondary-50 text-left text-xs font-medium text-secondary-500 uppercase tracking-wider">
                  处理建议
                </th>
              </tr>
            </thead>
            <tbody class="bg-white divide-y divide-secondary-200">
              <tr>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  2024-01-01 10:30:00
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  溶解氧
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  4.8 mg/L
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-warning-100 text-warning-800">
                    偏低
                  </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-500">
                  开启增氧设备，增加水体溶氧
                </td>
              </tr>
              <tr>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  2024-01-01 08:15:00
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  温度
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-900">
                  28.5 °C
                </td>
                <td class="px-6 py-4 whitespace-nowrap">
                  <span class="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-warning-100 text-warning-800">
                    偏高
                  </span>
                </td>
                <td class="px-6 py-4 whitespace-nowrap text-sm text-secondary-500">
                  增加水体流动，降低水温
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'WaterQualityView',
  mounted() {
    // 初始化图表
    this.initCharts()
  },
  methods: {
    initCharts() {
      // 这里将集成ECharts图表库
      // 暂时显示占位内容
      console.log('初始化水质监测图表')
    }
  }
}
</script>

<style scoped>
/* 组件特定样式 */
</style>