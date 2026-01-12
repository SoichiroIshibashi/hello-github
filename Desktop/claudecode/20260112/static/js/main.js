// メインJavaScriptファイル

// htmxイベントハンドラー
document.addEventListener('DOMContentLoaded', function() {
    // htmx リクエスト開始時
    document.body.addEventListener('htmx:beforeRequest', function(event) {
        console.log('Request started:', event.detail.path);
    });

    // htmx リクエスト完了時
    document.body.addEventListener('htmx:afterRequest', function(event) {
        console.log('Request completed:', event.detail.path);

        // 成功時にフェードインアニメーション
        if (event.detail.successful) {
            const target = event.detail.target;
            if (target) {
                target.classList.add('fade-in');
                setTimeout(() => {
                    target.classList.remove('fade-in');
                }, 300);
            }
        }
    });

    // htmx エラー時
    document.body.addEventListener('htmx:responseError', function(event) {
        console.error('Request error:', event.detail);

        // エラーメッセージを表示
        const target = event.detail.target;
        if (target) {
            target.innerHTML = `
                <div class="bg-red-50 border border-red-200 rounded-lg p-6">
                    <div class="flex">
                        <div class="flex-shrink-0">
                            <svg class="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                                <path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clip-rule="evenodd" />
                            </svg>
                        </div>
                        <div class="ml-3">
                            <h3 class="text-sm font-medium text-red-800">
                                エラーが発生しました
                            </h3>
                            <div class="mt-2 text-sm text-red-700">
                                <p>サーバーとの通信に失敗しました。もう一度お試しください。</p>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        }
    });
});

// ユーティリティ関数

/**
 * 数値をカンマ区切りでフォーマット
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/**
 * パーセンテージをフォーマット
 */
function formatPercent(num, decimals = 2) {
    return num.toFixed(decimals) + '%';
}

/**
 * 日付をフォーマット
 */
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('ja-JP', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit'
    });
}

/**
 * 戦略パラメータの表示/非表示を切り替え
 */
function toggleStrategyParams() {
    const strategy = document.getElementById('strategy').value;
    const maParams = document.getElementById('ma_params');
    const rsiParams = document.getElementById('rsi_params');

    if (strategy === 'ma_cross') {
        maParams.style.display = 'block';
        rsiParams.style.display = 'none';
    } else if (strategy === 'rsi') {
        maParams.style.display = 'none';
        rsiParams.style.display = 'block';
    } else if (strategy === 'combined') {
        maParams.style.display = 'block';
        rsiParams.style.display = 'block';
    }
}

/**
 * ページ上部にスクロール
 */
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

/**
 * 要素までスクロール
 */
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}
