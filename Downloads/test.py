import streamlit as st
import time

st.set_page_config(page_title="AutoDev Triage Agent 控制台", layout="wide")

st.title("🤖 AutoDev Triage - 多智能体 Issue 处理中心")
st.markdown("基于大模型驱动的自动化 GitHub Issue 分析、测试生成与 PR 提交系统")

# 侧边栏配置
with st.sidebar:
    st.header("⚙️ Agent 配置")
    st.selectbox("底层模型选择", ["Xiaomi MiMo 100T (申请中)", "Claude 3.5 Sonnet", "GPT-4o"])
    st.slider("推理深度 (长链推理步数)", 1, 10, 5)
    st.text_input("目标 GitHub 仓库", value="your-company/core-backend")

# 主界面
issue_url = st.text_input("请输入需要 Agent 分析的 Issue URL 或报错日志:")

if st.button("🚀 启动多 Agent 协作流"):
    if not issue_url:
        st.warning("请输入 Issue 链接或日志内容")
    else:
        st.info("任务已下发，Agent 编排引擎启动中...")
        
        # 模拟进度
        with st.status("Agent 协作处理中...", expanded=True) as status:
            st.write("🕵️‍♂️ **预处理 Agent**: 正在抓取 Issue 内容和评论上下文...")
            time.sleep(1.5)
            
            st.write("🧠 **分发 Agent**: 意图识别完成。分类判定为 [Bug]，包含堆栈溢出特征。")
            time.sleep(1.5)
            
            st.write("🔗 **长链推理 Agent**: 正在拉取 src/main/java 目录树...")
            time.sleep(1)
            st.write("🔗 **长链推理 Agent**: 发现潜在的空指针异常 (NullPointerException) 于 `UserService.java:142`。")
            st.write("🔗 **长链推理 Agent**: 正在尝试生成复现该问题的单元测试代码...")
            time.sleep(2)
            
            st.write("🛠️ **修复 Agent**: 测试运行失败，成功复现问题！正在生成修复方案并提交 Draft PR...")
            time.sleep(1.5)
            
            status.update(label="处理完成！", state="complete", expanded=True)
            
        st.success("✅ 多 Agent 协作流执行完毕！")
        
        # 模拟输出结果
        st.subheader("📊 Agent 产出物摘要")
        col1, col2 = st.columns(2)
        with col1:
            st.code("""
// 长链推理 Agent 生成的复现测试
@Test
public void testUserLogin_NullToken_ThrowsException() {
    UserService service = new UserService();
    // 模拟导致 Issue 的边界条件
    assertThrows(NullPointerException.class, () -> {
        service.authenticate(null, "device_01");
    });
}
            """, language="java")
        with col2:
            st.code("""
// 修复 Agent 建议的补丁 (Draft PR)
--- a/src/UserService.java
+++ b/src/UserService.java
@@ -140,6 +140,9 @@
 public AuthResult authenticate(String token, String deviceId) {
+    if (token == null || token.isEmpty()) {
+        return AuthResult.failed("Invalid token");
+    }
     Session session = sessionManager.parse(token);
     // ...
            """, language="diff")
