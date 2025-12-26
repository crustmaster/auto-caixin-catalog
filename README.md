# Auto Caixin Catalog (财新周刊自动化目录推送)

这是一个自动化工具，用于每周抓取《财新周刊》最新一期的封面、目录及文章摘要，并通过邮件和微信推送给您。

## 功能
- **抓取**: 自动获取《财新周刊》最新一期的封面图、期号、日期。
- **目录**: 获取当期所有文章的标题、分类和简短摘要（如有）。
- **推送**:
  - **邮件**: HTML 格式邮件，包含封面图和详细目录。
  - **微信**: 通过 PushPlus 推送 Markdown 格式消息。

## 使用方法

### 方式一：GitHub Actions (推荐)
无需本地运行，完全免费且自动化。

1. **Fork** 本仓库到您的 GitHub 账号。
2. 进入仓库的 **Settings** -> **Secrets and variables** -> **Actions**。
3. 添加以下 Repository Secrets:
   - `SMTP_SERVER`: 邮件 SMTP 服务器 (如 `smtp.qq.com`)
   - `SMTP_PORT`: 邮件 SMTP 端口 (如 `465`)
   - `SMTP_USER`: 发件人邮箱 (如 `your_email@qq.com`)
   - `SMTP_PASSWORD`: 邮箱授权码/密码
   - `TO_EMAIL`: 收件人邮箱
   - `PUSHPLUS_TOKEN`: (可选) [PushPlus](http://www.pushplus.plus/) 的 Token，用于微信推送。
4. 启用 Actions: 进入 **Actions** 标签页，启用 Workflow。
5. 任务已设定为每周一上午 9:00 (北京时间) 自动运行。您也可以在 Actions 页面手动点击 "Run workflow" 测试。

### 方式二：本地运行

1. 克隆代码:
   ```bash
   git clone <repo_url>
   cd auto_caixin_catalog
   ```

2. 安装依赖:
   ```bash
   pip install -r requirements.txt
   ```

3. 配置环境变量:
   复制 `.env.example` 为 `.env`，并填入您的配置信息。

4. 运行:
   ```bash
   python main.py
   ```

## 注意事项
- 本工具仅抓取公开可见的标题和摘要，不涉及付费墙后的全文内容抓取。
- 请确保您的 SMTP 服务已开启（如 QQ 邮箱需在设置中开启 SMTP 并获取授权码）。
