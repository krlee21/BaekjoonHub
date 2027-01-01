#include <stdio.h>

int main() {
	
	int len;
	int score, /*stack,*/ bonus = 0;
	
	scanf("%d", &len);
	
	int board[len];
	
	
	
	
	
	for(int i = 0; i < len; i++) {
		scanf("%d", &board[i]);
	}
	
	for(int i = 0; i < len; i++) {
		if(board[i] == 0) {
			bonus = 0;
			//stack++;
		}
		if(board[i] == 1){
			score ++;
			score += bonus;
			bonus++;
		}
	
	}
	
	printf("%d", score);
	
	return 0;

}