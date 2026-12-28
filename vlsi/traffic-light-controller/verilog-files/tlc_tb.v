`timescale 1ns/1ps
module tlc_tb;
wire [2:0] n,e,s,w;
reg clk,rst;
tlc DUT (n,s,e,w,clk,rst);
initial
  begin
  clk=5'd1;
  forever #5 clk=~clk;
 end
initial
  begin
  rst=5'd1;
  #20;
  rst=5'd0;
  #1000;
  $stop;
 end
endmodule
